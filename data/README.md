# Test images

Every image the course uses is cached here as a small PNG so the notebooks
run **offline**.  There are no downloads at runtime.  Each example in the
notebooks uses one of these pictures (or a tiny synthetic grid for a
step-by-step calculation).

| File | Shape | What it is | Source |
|---|---|---|---|
| `camera.png` | 512×512, grey | A person holding a camera; used for pixels, point operations, filtering and edges | Photograph by Lav Varshney, public-domain dedication; distributed with scikit-image |
| `astronaut.png` | 512×512, colour | Portrait of astronaut Eileen Collins; used for arrays and geometric transforms | NASA photograph (public domain), distributed with scikit-image |
| `peppers.png` | 512×512, colour | The standard “peppers” test image; used for colour spaces and hue segmentation | USC-SIPI Image Database, Miscellaneous volume, catalog 4.2.07 |
| `baboon.png` | 512×512, colour | The standard “baboon” / mandrill test image; used for spatial filtering | USC-SIPI Image Database, Miscellaneous volume, catalog 4.2.03 |
| `coffee.png` | 400×600, colour | A coffee cup; used for histograms | Photograph by Rachel Michetti, courtesy of Pikolo Espresso Bar, public-domain dedication; distributed with scikit-image |
| `chelsea.png` | 300×451, colour | A cat (Chelsea); spare colour example | Photograph by Stefan van der Walt, public-domain dedication; distributed with scikit-image |
| `coins.png` | 303×384, grey | Greek coins from Pompeii; used for morphology, Otsu, connected components | Brooklyn Museum Collection, distributed with scikit-image |
| `moon.png` | 512×512, grey | Low-contrast view of the lunar surface; used for the 2-D Fourier transform | Distributed with scikit-image as a standard test image |
| `text.png` | 172×448, grey | Printed lettering; used as a corner-detection example | Wikipedia file “Corner.png” (public domain), distributed with scikit-image |
| `page.png` | 191×384, grey | A scanned page with uneven illumination | Distributed with scikit-image as a standard test image |
| `horse.png` | 328×400, binary | Silhouette of a horse; spare binary example | Andreas Preuss (marauder), Openclipart, public-domain dedication; distributed with scikit-image |

The USC-SIPI images were retrieved from the database at
https://sipi.usc.edu/database/ (volume “misc”) and stored here as 512×512
PNG files for educational use in this course.  The scikit-image pictures
were exported from `skimage.data` (scikit-image 0.26) and stored as PNG so
CI never needs a network connection.

This file is a provenance / attribution note only.
