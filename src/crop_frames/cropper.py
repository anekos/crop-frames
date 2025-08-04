from pathlib import Path

import numpy as np
from PIL import Image


def crop_white_frame(image: Image.Image, threshold: int = 240) -> Image.Image:
    """画像の白い枠を削除する関数.

    Args:
        image: 処理対象の画像
        threshold: 白とみなすRGB値の閾値（0-255）

    Returns:
        白い枠を削除した画像
    """
    img_array = np.array(image)

    if len(img_array.shape) == 2:
        gray = img_array
    else:
        gray = np.mean(img_array[:, :, :3], axis=2)

    non_white_mask = gray < threshold
    non_white_coords = np.where(non_white_mask)

    if len(non_white_coords[0]) == 0:
        return image

    top = non_white_coords[0].min()
    bottom = non_white_coords[0].max()
    left = non_white_coords[1].min()
    right = non_white_coords[1].max()

    cropped_image = image.crop((left, top, right + 1, bottom + 1))

    return cropped_image


def crop_white_frame_from_path(
    input_path: Path, output_path: Path, threshold: int = 240
) -> None:
    """ファイルパスから画像を読み込み、白い枠を削除して保存する関数.

    Args:
        input_path: 入力画像のファイルパス
        output_path: 出力画像のファイルパス
        threshold: 白とみなすRGB値の閾値（0-255）
    """
    with Image.open(input_path) as image:
        cropped_image = crop_white_frame(image, threshold)
        cropped_image.save(output_path)
