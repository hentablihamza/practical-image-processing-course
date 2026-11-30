# Practical Image Processing — a hands-on course in classical computer vision

[![CI](https://github.com/hentablihamza/practical-image-processing-course/actions/workflows/ci.yml/badge.svg)](https://github.com/hentablihamza/practical-image-processing-course/actions/workflows/ci.yml)
[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/hentablihamza/practical-image-processing-course/blob/main/notebooks/01_digital_images.ipynb)
![Python](https://img.shields.io/badge/python-3.11-blue)
![Notebooks](https://img.shields.io/badge/notebooks-Jupyter-orange)

A practical, notebook-first course that takes you from a grid of pixels to a
working classical vision pipeline, one idea at a time. You learn how a digital
image is stored, how colour spaces work, how point operations and histograms
change appearance, how convolution, edges and the 2-D Fourier transform are
implemented, and how morphology, geometric warps, Otsu, connected components
and Harris corners fit together.

Every important algorithm is **written by hand in NumPy first**, then checked
against OpenCV and scikit-image. Every figure is produced by executed code.
Every notebook opens in Google Colab with one click. There is no machine
learning in this course, and no large dataset: each example uses one small,
classic test image cached in [`data/`](data/).

![A taste of the course](docs/figures/00_hero.png)

## Who it is for

- Master's and advanced undergraduate students taking a first course in image
  processing or computer vision
- Scientists who call `cv2.Canny` or `skimage.filters` and want to know what
  those functions actually do
- Teachers who need a short, executable set of lecture notebooks with
  before-and-after figures

You need basic Python and a little NumPy. No prior image processing is assumed.

## About this course

This material was used for teaching computer vision and image processing to
**Master 1 (M1) students at the University of Médéa**. It has been reorganised
into self-contained, executable Jupyter notebooks so that anyone can follow it
on their own.

## Notebooks

| # | Notebook | Topics | Colab |
|---|---|---|---|
| 01 | [Digital images 101](notebooks/01_digital_images.ipynb) | pixels, arrays, coordinates, resolution, bit depth | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/hentablihamza/practical-image-processing-course/blob/main/notebooks/01_digital_images.ipynb) |
| 02 | [Colour](notebooks/02_color.ipynb) | RGB channels, greyscale, HSV / HSI, YCbCr, hue segmentation | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/hentablihamza/practical-image-processing-course/blob/main/notebooks/02_color.ipynb) |
| 03 | [Point operations](notebooks/03_point_operations.ipynb) | brightness, contrast, negative, log, gamma, thresholding | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/hentablihamza/practical-image-processing-course/blob/main/notebooks/03_point_operations.ipynb) |
| 04 | [Histograms](notebooks/04_histograms.ipynb) | histogram and CDF, equalization by hand, CLAHE, matching | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/hentablihamza/practical-image-processing-course/blob/main/notebooks/04_histograms.ipynb) |
| 05 | [Spatial filtering](notebooks/05_spatial_filtering.ipynb) | convolution step by step, box, Gaussian, median, sharpening, denoising | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/hentablihamza/practical-image-processing-course/blob/main/notebooks/05_spatial_filtering.ipynb) |
| 06 | [Edge detection](notebooks/06_edge_detection.ipynb) | gradients, Sobel, Prewitt, Laplacian, Canny | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/hentablihamza/practical-image-processing-course/blob/main/notebooks/06_edge_detection.ipynb) |
| 07 | [The frequency domain](notebooks/07_frequency_domain.ipynb) | 2-D FFT, low-pass and high-pass, notch filter | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/hentablihamza/practical-image-processing-course/blob/main/notebooks/07_frequency_domain.ipynb) |
| 08 | [Morphology](notebooks/08_morphology.ipynb) | erosion, dilation, opening, closing, morphological gradient | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/hentablihamza/practical-image-processing-course/blob/main/notebooks/08_morphology.ipynb) |
| 09 | [Geometric transforms](notebooks/09_geometric_transforms.ipynb) | resize, interpolation, rotation, affine, perspective | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/hentablihamza/practical-image-processing-course/blob/main/notebooks/09_geometric_transforms.ipynb) |
| 10 | [Segmentation and features](notebooks/10_segmentation_and_features.ipynb) | Otsu, region growing, connected components, Harris corners, mini-project | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/hentablihamza/practical-image-processing-course/blob/main/notebooks/10_segmentation_and_features.ipynb) |

Each notebook has learning objectives, explanations in markdown, before-and-after
figures, executed code with real outputs, and one or two exercises with
collapsible solutions.

## A taste of the figures

Every figure is generated by the notebooks from the cached test images
(see [`docs/figures/`](docs/figures/)).

| | |
|---|---|
| ![Bit depth](docs/figures/01_bit_depth.png) | ![Hue segmentation](docs/figures/02_hue_segmentation.png) |
| ![Log and gamma](docs/figures/03_log_gamma.png) | ![Histogram equalization](docs/figures/04_equalization.png) |
| ![Convolution, step by step](docs/figures/05_convolution_steps.png) | ![Denoising](docs/figures/05_denoise.png) |
| ![Canny edges](docs/figures/06_canny.png) | ![Notch filter](docs/figures/07_notch.png) |
| ![Opening, closing, gradient](docs/figures/08_open_close_gradient.png) | ![Perspective warp](docs/figures/09_perspective.png) |
| ![Otsu threshold](docs/figures/10_otsu.png) | ![Count the coins](docs/figures/10_mini_project.png) |

## Test images

All pictures are small PNGs in [`data/`](data/), so the notebooks run fully
offline.  See [`data/README.md`](data/README.md) for shapes and sources.

- **camera**, **astronaut**, **coffee**, **chelsea**, **coins**, **moon**,
  **text**, **page**, **horse** — exported from `skimage.data`
- **peppers** and **baboon** (mandrill) — USC-SIPI Miscellaneous volume,
  catalog 4.2.07 and 4.2.03, stored here at 512×512

Each example in a notebook uses one of these (or a tiny synthetic grid when we
compute a convolution by hand).

## How to run

**Google Colab (no install).** Click a Colab badge above. The first cell of
every notebook installs what is missing and clones this repository for its
cached images and the shared helper.

**Locally.**

```bash
git clone https://github.com/hentablihamza/practical-image-processing-course.git
cd practical-image-processing-course
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
jupyter lab notebooks/
```

No download is required at runtime: every test image already lives in `data/`.

## Continuous integration

On every push, GitHub Actions executes **every** notebook from top to bottom
on Python 3.11 with `jupyter nbconvert --execute`, fully offline.

## Repository layout

```text
imgproc.py          shared helpers (load images, display, NumPy implementations)
notebooks/          the ten course notebooks
data/               cached test images (see data/README.md)
docs/figures/       every figure in this README, generated by the notebooks
```

## Author

**Hamza Hentabli, Ph.D.**
- Google Scholar: https://scholar.google.com/citations?user=-7dUlnMAAAAJ
- ORCID: [0000-0002-9530-2815](https://orcid.org/0000-0002-9530-2815)
- LinkedIn: https://www.linkedin.com/in/hentabli-hamza/

### Related repositories

- [practical-nlp-course](https://github.com/hentablihamza/practical-nlp-course) — a hands-on course in classical natural language processing
- [siamese-networks-explained](https://github.com/hentablihamza/siamese-networks-explained) — Siamese networks for similarity learning, with a small chemistry example
- [practical-cheminformatics-course](https://github.com/hentablihamza/practical-cheminformatics-course) — hands-on cheminformatics with RDKit

## Citation

If you use this course, please cite it via [`CITATION.cff`](CITATION.cff)
(GitHub's “Cite this repository” button).
