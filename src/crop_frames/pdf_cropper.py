"""PDFの白い枠を削除するための関数群."""

import io
from pathlib import Path

import fitz
from PIL import Image

from .cropper import crop_white_frame


def crop_pdf_white_frames(
    input_path: Path, output_path: Path, threshold: int = 240, dpi: int = 300
) -> None:
    """PDFの各ページから白い枠を削除する.

    Args:
        input_path: 入力PDFのファイルパス
        output_path: 出力PDFのファイルパス
        threshold: 白とみなすRGB値の閾値（0-255）
        dpi: PDF→画像変換時の解像度
    """
    doc = fitz.open(input_path)
    output_doc = fitz.open()

    for page_num in range(doc.page_count):
        page = doc[page_num]

        mat = fitz.Matrix(dpi / 72, dpi / 72)
        pix = page.get_pixmap(matrix=mat)
        img_data = pix.tobytes("png")

        image = Image.open(io.BytesIO(img_data))
        cropped_image = crop_white_frame(image, threshold)

        img_bytes = io.BytesIO()
        cropped_image.save(img_bytes, format="PNG")
        img_bytes.seek(0)

        img_rect = fitz.Rect(0, 0, cropped_image.width, cropped_image.height)
        new_page = output_doc.new_page(width=img_rect.width, height=img_rect.height)
        new_page.insert_image(img_rect, stream=img_bytes.read())

    output_doc.save(output_path)
    doc.close()
    output_doc.close()
