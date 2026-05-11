import firebase_admin
from firebase_admin import credentials, db

cred = credentials.Certificate("[chave json]")
firebase_admin.initialize_app(cred, {
    "databaseURL": "[link]"
})

pratos_ref = db.reference("pratos")
mesas_ref = db.reference("mesas")
pedidos_ref = db.reference("pedidos")