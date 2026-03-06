# *- coding: utf-8 -*-

{
    'name': "BL Simple",
    'summary': "Bon de Livraison simple sans prix",
    'description': """
        Ce module permet de générer des rapports de bon de livraison (BL) simples.
    """,
    'depends': [
        'stock','sale','web',
    ],

    'data': [
         'report/bl_simple_view.xml',       
    ],
    
    'category': 'ventes',
    "installable": True,
    "application": True,
    "sequence": 4,
    'version': '1.0.0',
    "license": "LGPL-3",
    'author': "ismael",
    'website': "",

}
