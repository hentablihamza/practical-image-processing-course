"""Helpers for the Practical Image Processing course.

Notebooks implement the important algorithms by hand in NumPy first, then
compare with OpenCV and scikit-image.  This module holds shared utilities:
loading the cached test images, type conversions, side-by-side display,
and a small set of the same algorithms for later notebooks to reuse.
"""

from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parent
DATA_DIR = ROOT / "data"
FIGURE_DIR = ROOT / "docs" / "figures"

# Short names -> files in data/.  "mandrill" is accepted as an alias of baboon.
_IMAGE_FILES = {
    "astronaut": "astronaut.png",
    "baboon": "baboon.png",
    "camera": "camera.png",
    "chelsea": "chelsea.png",
    "coffee": "coffee.png",
    "coins": "coins.png",
    "horse": "horse.png",
    "moon": "moon.png",
    "page": "page.png",
    "peppers": "peppers.png",
    "text": "text.png",
}
_ALIASES = {"mandrill": "baboon"}


def available_images():
    """Names of course images that are present in data/."""
    names = [n for n, f in _IMAGE_FILES.items() if (DATA_DIR / f).is_file()]
    return names


def load(name: str, as_gray: bool = False) -> np.ndarray:
    """Load a cached course image as a uint8 array (H, W) or (H, W, 3) RGB.

    Images are read from data/ only, so the notebooks run fully offline.
    """
    key = name.strip().lower()
    key = _ALIASES.get(key, key)
    if key not in _IMAGE_FILES:
        known = ", ".join(available_images())
        raise KeyError(f"Unknown image {name!r}. Known: {known}")
    path = DATA_DIR / _IMAGE_FILES[key]
    if not path.is_file():
        raise FileNotFoundError(f"Missing {path}. It should be cached in data/.")
    arr = np.asarray(Image.open(path))
    if as_gray:
        return rgb_to_gray(arr, keep_uint8=True) if arr.ndim == 3 else arr
    return arr


def as_float(img) -> np.ndarray:
    """Convert an image to float64 in [0, 1]."""
    img = np.asarray(img)
    if img.dtype == bool:
        return img.astype(np.float64)
    if np.issubdtype(img.dtype, np.floating):
        out = img.astype(np.float64)
        if out.size and np.nanmax(out) > 1.5:
            out = out / 255.0
        return out
    maxv = float(np.iinfo(img.dtype).max)
    return img.astype(np.float64) / maxv


def as_uint8(img) -> np.ndarray:
    """Convert an image to uint8 in {0, ..., 255}."""
    img = np.asarray(img)
    if img.dtype == np.uint8:
        return img
    if img.dtype == bool:
        return img.astype(np.uint8) * 255
    f = img.astype(np.float64)
    if f.size and np.nanmax(f) <= 1.5:
        f = f * 255.0
    return np.clip(np.round(f), 0, 255).astype(np.uint8)


def is_color(img) -> bool:
    return np.asarray(img).ndim == 3 and np.asarray(img).shape[-1] >= 3


def rgb_to_gray(img, weights=(0.299, 0.587, 0.114), keep_uint8=False) -> np.ndarray:
    """Luminance grayscale.  Pass-through if the image is already 2-D."""
    img = np.asarray(img)
    if img.ndim == 2:
        return img if not keep_uint8 else as_uint8(img)
    f = as_float(img[..., :3])
    gray = f @ np.asarray(weights, dtype=np.float64)
    gray = np.clip(gray, 0.0, 1.0)
    return as_uint8(gray) if keep_uint8 else gray


def _display_image(ax, im, cmap="gray"):
    im = np.asarray(im)
    if im.ndim == 2:
        if im.dtype == bool:
            ax.imshow(im, cmap=cmap, vmin=0, vmax=1)
        elif np.issubdtype(im.dtype, np.floating):
            vmax = 1.0 if (im.size and np.nanmax(im) <= 1.5) else 255.0
            ax.imshow(im, cmap=cmap, vmin=0, vmax=vmax)
        else:
            ax.imshow(im, cmap=cmap)
    else:
        if np.issubdtype(im.dtype, np.floating):
            scale = 1.0 if (im.size and np.nanmax(im) <= 1.5) else 255.0
            ax.imshow(np.clip(im / scale, 0.0, 1.0))
        else:
            ax.imshow(im)


def show_images(images, titles=None, cmap="gray", ncols=None, figsize=None, save=None):
    """Show one or more images side by side.  Optionally save under docs/figures/."""
    images = list(images)
    n = len(images)
    if n == 0:
        raise ValueError("No images to show.")
    if titles is None:
        titles = [""] * n
    if ncols is None:
        ncols = n
    nrows = int(np.ceil(n / ncols))
    if figsize is None:
        figsize = (3.3 * ncols, 3.3 * nrows)
    fig, axes = plt.subplots(nrows, ncols, figsize=figsize)
    axes = np.atleast_1d(axes).ravel()
    for ax, im, title in zip(axes, images, titles):
        _display_image(ax, im, cmap=cmap)
        ax.set_title(title)
        ax.axis("off")
    for ax in axes[n:]:
        ax.set_visible(False)
    fig.tight_layout()
    if save is not None:
        save_figure(fig, save)
    return fig


def save_figure(fig, name):
    """Save a figure under docs/figures/ (or to an absolute path)."""
    path = Path(name)
    if not path.is_absolute():
        path = FIGURE_DIR / path
    path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(path, dpi=120, bbox_inches="tight")
    try:
        print("saved", path.relative_to(ROOT))
    except ValueError:
        print("saved", path)
    return path


# ---------------------------------------------------------------------------
# Small, reusable NumPy implementations (the notebooks derive these by hand)
# ---------------------------------------------------------------------------

def _window_filter(image, kernel, mode="same", reduce="sum"):
    """Slide `kernel` over `image` ('same' or 'valid').  Colour images go channel-wise."""
    from numpy.lib.stride_tricks import sliding_window_view

    image = np.asarray(image, dtype=np.float64)
    kernel = np.asarray(kernel, dtype=np.float64)
    if image.ndim == 3:
        chans = [_window_filter(image[..., c], kernel, mode=mode, reduce=reduce)
                 for c in range(image.shape[2])]
        return np.stack(chans, axis=-1)
    if kernel.ndim != 2 or image.ndim != 2:
        raise ValueError("Expected a 2-D image and a 2-D kernel (or a colour image).")
    kh, kw = kernel.shape
    if mode == "valid":
        padded = image
    elif mode == "same":
        pad_h, pad_w = kh // 2, kw // 2
        padded = np.pad(image, ((pad_h, kh - 1 - pad_h), (pad_w, kw - 1 - pad_w)))
    else:
        raise ValueError("mode must be 'same' or 'valid'")
    windows = sliding_window_view(padded, (kh, kw))
    if reduce == "sum":
        return np.einsum("ijhw,hw->ij", windows, kernel)
    if reduce == "median":
        return np.median(windows, axis=(-2, -1))
    raise ValueError(f"unknown reduce={reduce!r}")


def convolve2d(image, kernel, mode="same"):
    """2-D convolution with a flipped kernel (true convolution), 'same' or 'valid'.

    A 3-D colour image is filtered channel by channel.  The border of a
    'same' result is padded with zeros.
    """
    kernel = np.asarray(kernel, dtype=np.float64)
    return _window_filter(image, np.flipud(np.fliplr(kernel)), mode=mode, reduce="sum")


def correlate2d(image, kernel, mode="same"):
    """2-D cross-correlation (kernel is not flipped).  Used by Sobel / box filters."""
    return _window_filter(image, kernel, mode=mode, reduce="sum")


def gaussian_kernel(size=5, sigma=1.0):
    """Separable-style 2-D Gaussian kernel, odd size, normalised to sum to 1."""
    if size % 2 == 0:
        raise ValueError("kernel size must be odd")
    r = size // 2
    y, x = np.mgrid[-r : r + 1, -r : r + 1]
    k = np.exp(-(x**2 + y**2) / (2.0 * sigma**2))
    k /= k.sum()
    return k


def box_kernel(size=3):
    if size % 2 == 0:
        raise ValueError("kernel size must be odd")
    k = np.ones((size, size), dtype=np.float64)
    k /= k.size
    return k


def median_filter(image, size=3):
    """Grey-level median filter, zero-padded, odd window size."""
    if size % 2 == 0:
        raise ValueError("window size must be odd")
    kernel = np.ones((size, size), dtype=np.float64)
    return _window_filter(image, kernel, mode="same", reduce="median")


def histogram(image, bins=256, range=(0, 256)):
    """Histogram of a uint8 or [0, 1] grey image.  Returns (counts, bin_edges)."""
    image = np.asarray(image)
    if np.issubdtype(image.dtype, np.floating) and (image.size == 0 or np.nanmax(image) <= 1.5):
        values = as_uint8(image).ravel()
    else:
        values = image.astype(np.int64).clip(int(range[0]), int(range[1]) - 1).ravel()
    counts = np.bincount(values, minlength=bins).astype(np.float64)
    if len(counts) > bins:
        counts = counts[:bins]
    edges = np.arange(bins + 1)
    return counts, edges


def equalize_histogram(image):
    """Global histogram equalization on a grey image.  Returns uint8."""
    gray = as_uint8(image if not is_color(image) else rgb_to_gray(image, keep_uint8=True))
    counts, _ = histogram(gray)
    cdf = np.cumsum(counts)
    # Use the first non-zero cdf value so a constant background stays dark.
    cdf_min = cdf[counts > 0][0] if np.any(counts > 0) else 0.0
    denom = (gray.size - cdf_min)
    lut = np.zeros(256, dtype=np.uint8)
    if denom > 0:
        lut = np.clip(np.round((cdf - cdf_min) / denom * 255.0), 0, 255).astype(np.uint8)
    return lut[gray]


def otsu_threshold(image):
    """Otsu's threshold on a grey image.  Returns (threshold, binary_uint8)."""
    gray = as_uint8(image if not is_color(image) else rgb_to_gray(image, keep_uint8=True))
    counts, _ = histogram(gray)
    p = counts / counts.sum()
    omega = np.cumsum(p)
    mu = np.cumsum(p * np.arange(256))
    mu_t = mu[-1]
    # Between-class variance for t = 0..254 (split after grey level t)
    denom = omega * (1.0 - omega)
    denom = np.where(denom == 0, np.nan, denom)
    sigma_b = (mu_t * omega - mu) ** 2 / denom
    t = int(np.nanargmax(sigma_b))
    binary = np.where(gray > t, 255, 0).astype(np.uint8)
    return t, binary
