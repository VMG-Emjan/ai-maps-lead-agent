# -*- coding: utf-8 -*-
"""Bos cikti Excel'i kurar: Ajanslar + Il Durum (81 il).
Kullanim: python excel_init.py "C:/yol/Turkiye Agent.xlsx"
"""
import sys
import openpyxl
from openpyxl.styles import Font

OUT = sys.argv[1] if len(sys.argv) > 1 else "Turkiye Agent.xlsx"

ILLER = ['Adana','Adıyaman','Afyonkarahisar','Ağrı','Amasya','Ankara','Antalya','Artvin','Aydın','Balıkesir','Bilecik','Bingöl','Bitlis','Bolu','Burdur','Bursa','Çanakkale','Çankırı','Çorum','Denizli','Diyarbakır','Edirne','Elazığ','Erzincan','Erzurum','Eskişehir','Gaziantep','Giresun','Gümüşhane','Hakkâri','Hatay','Isparta','Mersin','İstanbul','İzmir','Kars','Kastamonu','Kayseri','Kırklareli','Kırşehir','Kocaeli','Konya','Kütahya','Malatya','Manisa','Kahramanmaraş','Mardin','Muğla','Muş','Nevşehir','Niğde','Ordu','Rize','Sakarya','Samsun','Siirt','Sinop','Sivas','Tekirdağ','Tokat','Trabzon','Tunceli','Şanlıurfa','Uşak','Van','Yozgat','Zonguldak','Aksaray','Bayburt','Karaman','Kırıkkale','Batman','Şırnak','Bartın','Ardahan','Iğdır','Yalova','Karabük','Kilis','Osmaniye','Düzce']

wb = openpyxl.Workbook()
ws = wb.active
ws.title = 'Ajanslar'
headers = ['Marka Ismi', 'Telefon no', 'E-Mail', 'WebSitesi', 'İl', 'İlçe', 'Rating', 'Kaynak Link']
for c, h in enumerate(headers, 1):
    ws.cell(1, c, h).font = Font(bold=True)
ws.freeze_panes = 'A2'
ws.auto_filter.ref = 'A1:H1'

d = wb.create_sheet('İl Durum')
for c, h in enumerate(['Plaka', 'İl', 'Durum', 'Bulunan Ajans', 'Son Güncelleme'], 1):
    d.cell(1, c, h).font = Font(bold=True)
for i, il in enumerate(ILLER, 1):
    d.cell(i + 1, 1, i)
    d.cell(i + 1, 2, il)
    d.cell(i + 1, 3, 0)
    d.cell(i + 1, 4, 0)
d.freeze_panes = 'A2'
d.auto_filter.ref = 'A1:E1'

wb.save(OUT)
print('Kuruldu:', OUT, '| iller:', len(ILLER))
