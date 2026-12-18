#!/usr/bin/env python3
"""SOSistem© - Resumen de las pruebas automáticas del sitio publicado.

Lee pruebas-reales/*.json y escribe datos/pruebas-sistema.json con el conteo de
reportes, verificaciones del sistema y verificaciones de las terminales por equipo.
© 2026 Víctor Hugo Ramírez Salgado, autor y titular · Ensenada, B. C.
Asistencia-IA
"""
import glob, json, os
tot = ok = rep = t_tot = t_ok = 0
equipos, ultima = set(), None
for f in sorted(glob.glob('pruebas-reales/2*.json')):
    try:
        d = json.load(open(f, encoding='utf-8'))
    except Exception:
        continue
    rep += 1
    ultima = d.get('fecha') or ultima
    for r in d.get('resultados', []):
        tot += 1; ok += bool(r.get('ok'))
        p = r.get('prueba', '')
        if 'terminal' in p.lower() or '/sos' in p.lower():
            t_tot += 1; t_ok += bool(r.get('ok'))
            eq = p.split('·')[-1].strip() if '·' in p else ''
            if eq.lower() in ('iphone', 'android', 'ipad', 'tableta', 'computadora', 'mac', 'reloj'): equipos.add(eq)
out = {'reportes': rep, 'verificaciones': tot, 'correctas': ok,
       'porcentaje': round(100 * ok / tot, 1) if tot else 0,
       'terminal_verificaciones': t_tot, 'terminal_correctas': t_ok,
       'equipos': sorted(equipos), 'ultima': ultima}
os.makedirs('datos', exist_ok=True)
json.dump(out, open('datos/pruebas-sistema.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(out)
