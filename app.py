import pandas as pd
import plotly.express as px

# je charge les données depuis google sheets
donnees = pd.read_csv('https://docs.google.com/spreadsheets/d/e/2PACX-1vSC4KusfFzvOsr8WJRgozzsCxrELW4G4PopUkiDbvrrV2lg0S19-zeryp02MC9WYSVBuzGCUtn8ucZW/pub?output=csv')

# je calcule le montant
donnees['montant'] = donnees['prix'] * donnees['qte']

# graphique exemple - ventes par région
figure = px.pie(donnees, values='qte', names='region', title='quantité vendue par région')
figure.write_html('ventes-par-region.html')
print('ventes-par-region.html généré avec succès !')

# graphique 1 - ventes par produit
ventes_produit = donnees.groupby('produit')['qte'].sum().reset_index()
fig1 = px.bar(ventes_produit, x='produit', y='qte', title='Ventes par Produit')
fig1.write_html('ventes-par-produit.html')
print('ventes-par-produit.html généré avec succès !')

# graphique 2 - CA par produit  
ca_produit = donnees.groupby('produit')['montant'].sum().reset_index()
fig2 = px.bar(ca_produit, x='produit', y='montant', title='CA par Produit')
fig2.write_html('ca-par-produit.html')
print('ca-par-produit.html généré avec succès !')

print('tous les graphiques sont prêts')