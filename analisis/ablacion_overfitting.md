# Ablación: qué parámetro del AG del 24-nov causa los fallos en KITTI 06

Se cambia un parámetro a la vez del mejor individuo del AG del 24-nov al valor de la configuración de Chris.

| Variante | ATE 07 (m) | ATE 06 (m) | Cobertura 06 | Frames sin pose en 06 |
|---|---|---|---|---|
| AG 24-nov (sin cambios) | 1.464 | 16.408 | 97.1 % | 32 |
| AG con disp_min de Chris (2.0) | 1.949 | 10.208 | 100.0 % | 0 |
| AG con lowe_ratio de Chris (0.75) | 2.374 | 8.701 | 100.0 % | 0 |
| AG con min_pnp_inliers de Chris (12) | 1.464 | 7.399 | 100.0 % | 0 |
| AG con orb_fastThreshold de Chris (10) | 1.836 | 30.001 | 95.6 % | 48 |
| Config. de Chris | 4.117 | 13.155 | 100.0 % | 0 |
