"""PDFの白い枠を削除するための関数群."""

from pathlib import Path

import fitz
import numpy as np
from tqdm import tqdm


def _merge_rect(current: fitz.Rect | None, other: fitz.Rect) -> fitz.Rect:
    if current is None:
        return other
    return current | other


def _content_rect_from_raster(page: fitz.Page, threshold: int, dpi: int) -> fitz.Rect:
    scale = dpi / 72
    pix = page.get_pixmap(matrix=fitz.Matrix(scale, scale), alpha=False)

    img = np.frombuffer(pix.samples, dtype=np.uint8).reshape(
        (pix.height, pix.width, pix.n)
    )
    if pix.n == 1:
        gray = img[:, :, 0]
    else:
        gray = np.mean(img[:, :, :3], axis=2)

    non_white_coords = np.where(gray < threshold)
    if non_white_coords[0].size == 0:
        return page.rect

    top = int(non_white_coords[0].min())
    bottom = int(non_white_coords[0].max())
    left = int(non_white_coords[1].min())
    right = int(non_white_coords[1].max())

    rect = fitz.Rect(
        left / scale,
        top / scale,
        (right + 1) / scale,
        (bottom + 1) / scale,
    )
    return rect & page.rect


def crop_pdf_white_frames(
    input_path: Path, output_path: Path, threshold: int = 240, dpi: int = 300
) -> None:
    """PDFの各ページから白い枠を削除する.

    Args:
        input_path: 入力PDFのファイルパス
        output_path: 出力PDFのファイルパス
        threshold: 白とみなすRGB値の閾値（0-255、現状は未使用）
        dpi: PDF→画像変換時の解像度（現状は未使用）
    """
    doc = fitz.open(input_path)

    # doc.page_count
    for page_num in tqdm(range(10), desc="Processing pages"):
        page = doc[page_num]
        page.set_cropbox(_content_rect_from_raster(page, threshold, dpi))

    doc.save(output_path)
    doc.close()
