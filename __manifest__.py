# -*- coding: utf-8 -*-
{
    'name': "Agri Management",
    'summary': "Manage agricultural holdings, crop cycles, tasks, inputs, harvests, machinery and equipment",
    'description': """
Agricultural Management Module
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
        'project',
        'product',
        'stock',
        'maintenance',
        'uom',
    ],
    'data': [
        'security/ir.model.access.csv',
        'data/agri_holding_sequence.xml',
        'data/agri_plot_sequence.xml',
        'data/agri_input_sequence.xml',
        'data/agri_harvest_sequence.xml',
        'views/agri_dashboard_views.xml',
        'views/holding_views.xml',
        'views/plot_views.xml',
        'views/crop_views.xml',
        'views/cycle_views.xml',
        'views/project_task_views.xml',
        'views/harvest_views.xml',
        'views/input_usage_views.xml',
        'views/maintenance_equipment_views.xml',   
        'views/equipment_usage_views.xml',
        'views/product_template_views.xml',
        'views/agri_menus.xml',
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