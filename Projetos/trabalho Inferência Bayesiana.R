
install.packages(
  "https://cran.r-project.org/src/contrib/Archive/LearnBayes/LearnBayes_2.15.tar.gz",
  repos = NULL,
  type = "source"
)

library(LearnBayes)
set.seed(1515)

n <- 30
theta_verdadeiro <- 3
sigma_verdadeiro <- 1.5

u <- rlogis(n, location = 0, scale = 1)
X <- theta_verdadeiro + sigma_verdadeiro * u

log_posteriori <- function(p, dados) {
  theta <- p[1]
  sigma <- p[2]
  if (sigma <= 0) {
    return(-Inf)
  }
  
  LL <- sum(dlogis(dados$X, location = theta, scale = sigma, log = TRUE))
  
  LP_theta <- dnorm(theta, mean = 0, sd = 10, log = TRUE)
  LP_sigma <- dexp(sigma, rate = 1, log = TRUE)
  
  LPJ <- LL + LP_theta + LP_sigma
  
  return(LPJ)
}


dados_lista <- list(X = X)
parm_initial <- c(3, 1.5)
Fit <- laplace(log_posteriori, mode = parm_initial, dados = dados_lista)

print(paste("Moda a Posteriori (theta, sigma):", paste(Fit$mode, collapse = ", ")))

cat("\nMatriz de Covariância a Posteriori (V^-1):\n")
print(Fit$var)

mode <- Fit$mode
std_devs <- sqrt(diag(Fit$var))

# Criar vetores de 100 pontos ao redor da moda
theta_grid <- seq(mode[1] - 3*std_devs[1], mode[1] + 3*std_devs[1], length.out = 100)
sigma_grid <- seq(mode[2] - 3*std_devs[2], mode[2] + 3*std_devs[2], length.out = 100)

# Filtrar valores de sigma < 0 (pois o log_posteriori retornará -Inf)
sigma_grid <- sigma_grid[sigma_grid > 0]

# Criar uma matriz para armazenar os valores da log-posteriori
z_grid <- matrix(NA, nrow = length(theta_grid), ncol = length(sigma_grid))

# 5b. Calcular a Log-Posteriori no Grid (pode demorar um segundo)
for (i in 1:length(theta_grid)) {
  for (j in 1:length(sigma_grid)) {
    # Vetor de parâmetros atual
    p_atual <- c(theta_grid[i], sigma_grid[j])
    
    # Calcular o log-posteriori
    z_grid[i, j] <- log_posteriori(p_atual, dados_lista)
  }
}

# 5c. Plotar os Gráficos
# (No RStudio, isso pode abrir em janelas separadas)

cat("Gráficos gerados. Verifique a janela de Plots.\n")

# Configurar a janela de plots para 1 linha, 2 colunas
par(mfrow = c(1, 2))

# Gráfico 1: Contorno (para ver a Normalidade)
contour(theta_grid, sigma_grid, z_grid, 
        nlevels = 20,
        xlab = "Theta", ylab = "Sigma",
        main = "Contornos da Log-Posteriori")
# Adicionar a moda encontrada
points(mode[1], mode[2], col = "red", pch = 19, cex = 1.5)


# Gráfico 2: 3D (para ver a Unimodalidade)
# (Expoenteamos para ver a "densidade" em vez do "log")
persp(theta_grid, sigma_grid, exp(z_grid), 
      theta = 30, phi = 25, 
      expand = 0.5, 
      col = "lightblue",
      xlab = "Theta", ylab = "Sigma", zlab = "Densidade Posteriori",
      main = "Superfície da Posteriori")

# Resetar a janela de plots
par(mfrow = c(1, 1))
install.packages("mvtnorm")
library(mvtnorm) # Para rmvt (gerar) e dmvt (densidade)

# --- 1. Definir Parâmetros da Proposta ---

library(mvtnorm)
moda_a <- Fit$mode
cov_a <- Fit$var
nu <- 5 
N_prop <- 10000

proposals <- matrix(NA, nrow = N_prop, ncol = 2)
i <- 1

while (i <= N_prop) {
  draws <- rmvt(n = 5000, delta = moda_a, sigma = cov_a, df = nu)
  
  valid_draws <- draws[draws[, 2] > 0, , drop = FALSE]
  
  if (nrow(valid_draws) > 0) {
    n_valid <- nrow(valid_draws)
    
    n_needed <- N_prop - i + 1
    
    n_to_use <- min(n_valid, n_needed)
    
    proposals[i:(i + n_to_use - 1), ] <- valid_draws[1:n_to_use, ]
    
    i <- i + n_to_use
  }
}

logpost_vals <- apply(proposals, 1, log_posteriori, dados = dados_lista)

logq_vals <- dmvt(proposals, delta = moda_a, sigma = cov_a, df = nu, log = TRUE)
log_ratios <- logpost_vals - logq_vals
log_M_est <- max(log_ratios[is.finite(log_ratios)])


u <- runif(N_prop)
log_accept_prob <- logpost_vals - log_M_est - logq_vals
accepted_indices <- which(log(u) < log_accept_prob)
accepted_samples <- proposals[accepted_indices, , drop = FALSE]
colnames(accepted_samples) <- c("theta", "sigma")

taxa_aceitacao <- nrow(accepted_samples) / N_prop
media_ra <- colMeans(accepted_samples)
mediana_ra <- apply(accepted_samples, 2, median)
ic_ra <- apply(accepted_samples, 2, quantile, probs = c(0.025, 0.975))

cat("Taxa de Aceitação:", round(taxa_aceitacao * 100, 2), "%\n\n")
cat("Média (theta, sigma):\n")
print(media_ra)
cat("\nMediana (theta, sigma):\n")
print(mediana_ra)
cat("\nIC 95% (theta, sigma):\n")
print(ic_ra)


log_w <- logpost_vals - logq_vals
log_w_stable <- log_w - max(log_w[is.finite(log_w)])
w_stable <- exp(log_w_stable)
w_norm <- w_stable / sum(w_stable)

ess <- 1 / sum(w_norm^2)
cat(paste("Tamanho Efetivo da Amostra (ESS) de", N_prop, "propostas:", round(ess, 1), "\n\n"))

resample_indices <- sample(1:N_prop, size = N_prop, replace = TRUE,
                           prob = w_norm)

sir_samples <- proposals[resample_indices, , drop = FALSE]
colnames(sir_samples) <- c("theta", "sigma")

media_sir <- colMeans(sir_samples)
mediana_sir <- apply(sir_samples, 2, median)
ic_sir <- apply(sir_samples, 2, quantile, probs = c(0.025, 0.975))

media_ra <- colMeans(accepted_samples)
mediana_ra <- apply(accepted_samples, 2, median)
ic_ra <- apply(accepted_samples, 2, quantile, probs = c(0.025, 0.975))

resumo_tabela_ra <- rbind(
  Media = media_ra,
  Mediana = mediana_ra,
  IC_2.5 = ic_ra[1, ],
  IC_97.5 = ic_ra[2, ]
)

resumo_tabela_sir <- rbind(
  Media = media_sir,
  Mediana = mediana_sir,
  IC_2.5 = ic_sir[1, ],
  IC_97.5 = ic_sir[2, ]
)

cat("\nResumo do Método RA (item b):\n")
print(round(resumo_tabela_ra, 4))

cat("\nResumo do Método SIR (item c):\n")
print(round(resumo_tabela_sir, 4))


set.seed(1515)

n_iter_gibbs <- 20000
burn_in_g <- 5000
thin_g <- 5

sd_theta_prop <- sqrt(var_theta) * 0.8
sd_logsigma_prop <- sqrt(var_logsigma) * 0.8

theta_cur <- start_theta
logsigma_cur <- log(start_sigma)

chain_gibbs <- matrix(NA, nrow = n_iter_gibbs, ncol = 2)
accept_theta <- 0
accept_logsigma <- 0

for (t in 1:n_iter_gibbs) {
  
  theta_prop <- rnorm(1, mean = theta_cur, sd = sd_theta_prop)
  sigma_fixed <- exp(logsigma_cur)
  lp_cur_theta <- log_posteriori(c(theta_cur, sigma_fixed), dados_lista)
  lp_prop_theta <- log_posteriori(c(theta_prop, sigma_fixed), dados_lista)
  log_alpha_t <- lp_prop_theta - lp_cur_theta
  if (is.finite(log_alpha_t) && log(runif(1)) < log_alpha_t) {
    theta_cur <- theta_prop
    accept_theta <- accept_theta + 1
  }
  
  logsigma_prop <- rnorm(1, mean = logsigma_cur, sd = sd_logsigma_prop)
  sigma_prop <- exp(logsigma_prop)
  lp_cur_logs <- log_posteriori(c(theta_cur, exp(logsigma_cur)), dados_lista) + log(exp(logsigma_cur))
  lp_prop_logs <- log_posteriori(c(theta_cur, sigma_prop), dados_lista) + log(sigma_prop)
  log_alpha_s <- lp_prop_logs - lp_cur_logs
  if (is.finite(log_alpha_s) && log(runif(1)) < log_alpha_s) {
    logsigma_cur <- logsigma_prop
    accept_logsigma <- accept_logsigma + 1
  }
  
  chain_gibbs[t, ] <- c(theta_cur, exp(logsigma_cur))
}

acc_rate_theta <- accept_theta / n_iter_gibbs
acc_rate_logsigma <- accept_logsigma / n_iter_gibbs

theta_g <- chain_gibbs[,1]
sigma_g <- chain_gibbs[,2]

keep_idx_g <- seq(from = burn_in_g + 1, to = n_iter_gibbs, by = thin_g)
theta_post_g <- theta_g[keep_idx_g]
sigma_post_g <- sigma_g[keep_idx_g]
acc_rate
summary_post(theta_post)
summary_post(sigma_post)
acc_rate_theta
acc_rate_logsigma
summary_post(theta_post_g)
summary_post(sigma_post_g)
tab_meth
cat("\n--- Taxa de aceitação (MH bivariado) ---\n")
print(acc_rate)

cat("\n--- Resumo posterior para theta (MH) ---\n")
print(summary_post(theta_post))

cat("\n--- Resumo posterior para sigma (MH) ---\n")
print(summary_post(sigma_post))

cat("\n--- Taxas de aceitação (Gibbs) ---\n")
print(acc_rate_theta)
print(acc_rate_logsigma)

cat("\n--- Resumo posterior para theta (Gibbs) ---\n")
print(summary_post(theta_post_g))

cat("\n--- Resumo posterior para sigma (Gibbs) ---\n")
print(summary_post(sigma_post_g))

cat("\n--- Tabela comparativa ---\n")
print(tab_meth)

