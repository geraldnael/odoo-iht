from odoo import models, fields


class ProjectProject(models.Model):
    _inherit = 'project.project'

    lokasi_proyek = fields.Text(
        string='Lokasi Proyek',
        help='Lokasi fisik tempat proyek dilaksanakan'
    )

    source_aplikasi_pendukung = fields.Char(
        string='Source Aplikasi Pendukung',
        help='URL aplikasi pendukung proyek'
    )

    daftar_pekerja_remote = fields.Json(
        string='Daftar Pekerja Remote',
        help='Data pekerja remote dalam format JSON',
        default=list
    )
