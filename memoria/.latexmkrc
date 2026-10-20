# Rutas absolutas de MacTeX y Homebrew, para que latexmk funcione
# aunque el editor o la terminal no las tengan en el PATH.
$ENV{PATH} = '/Library/TeX/texbin:/opt/homebrew/bin:' . ($ENV{PATH} // '');
$pdf_mode = 1;
