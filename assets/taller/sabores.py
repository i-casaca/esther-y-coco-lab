"""Los colores de cada sabor: se leen de esquemas/accent.json (hilo de marca). Roscón: nata, crema, trufa=cacao, solo=naranja."""
import json,os
TK=os.environ.get('ESQUEMAS',os.path.join(os.path.dirname(os.path.abspath(__file__)),'origen','accent.json'))
SAB=json.load(open(TK))
