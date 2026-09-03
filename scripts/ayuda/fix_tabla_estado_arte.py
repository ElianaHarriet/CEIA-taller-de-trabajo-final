"""Ajusta tabla estado del arte para evitar Overfull."""
import pathlib
p = pathlib.Path("memoria/Chapters/Chapter1.tex")
txt = p.read_text(encoding="utf-8")
txt = txt.replace(r"\setlength{\tabcolsep}{3pt}"+"\n"+r"\footnotesize", r"\setlength{\tabcolsep}{2.5pt}"+"\n"+r"\scriptsize")
txt = txt.replace(r"\begin{tabular}{p{2.2cm} p{3.0cm} p{3.2cm} p{2.8cm} p{3.2cm}}", r"\begin{tabular}{p{2.0cm} p{2.6cm} p{2.9cm} p{2.4cm} p{2.9cm}}")
p.write_text(txt, encoding="utf-8")
print("tabla ajustada")
