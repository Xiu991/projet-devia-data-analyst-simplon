-- Verification des donnees
SELECT * FROM ventes;

-- 3.a) Chiffre d'affaires total
SELECT SUM(prix * qte) AS CA_Total FROM ventes;

-- 3.b) Ventes par produit
SELECT produit, SUM(qte) AS Quantite, SUM(prix * qte) AS CA FROM ventes GROUP BY produit ORDER BY CA DESC;

-- 3.c) Ventes par region
SELECT region, SUM(qte) AS Quantite, SUM(prix * qte) AS CA FROM ventes GROUP BY region ORDER BY CA DESC;