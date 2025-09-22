# -*- coding: utf-8 -*-
{
    'name': "Agri Management",
    'summary': "Manage agricultural holdings, crop cycles, tasks, inputs, harvests, machinery and equipment",
    'description': """
Farm Management Module
=======================

This module helps manage agricultural holdings with a focus on plantations.
    """,
    'author': "scoderdz",
    'website': "https://github.com/scoderdz",
    'category': "Agriculture",
    'version': "1.0",
    'license': "LGPL-3",
    'depends': [
        'base',
    ],
    'assets': {
        'web.assets_backend': [
            'agri_management/static/src/js/*.js',
            'agri_management/static/src/css/*.css',
        ],
    },
    'installable': True,
    'application': True,
    'auto_install': False,
}