from pathlib import Path

import click

import crop_frames.cropper as cropper
import crop_frames.pdf_cropper as pdf_cropper

TypePath = click.types.Path(path_type=Path)


@click.group(context_settings={"show_default": True})
@click.pass_context
def main(ctx: click.Context) -> None:
    # ctx.obj = App()
    pass


@main.command(name="crop")
@click.argument("source", type=TypePath, required=True)
@click.argument("dest", type=TypePath, required=True)
def command_crop(source: Path, dest: Path) -> None:
    crop_file(source, dest)


def crop_file(source: Path, dest: Path) -> None:
    assert source.is_file(), f"Source {source} is not a file."
    assert not dest.exists(), f"Destination {dest} already exists."

    match source.suffix.lower():
        case ".jpg", ".jpeg", ".png":
            cropper.crop_white_frame_from_path(
                input_path=source, output_path=dest, threshold=240
            )
        case ".pdf":
            pdf_cropper.crop_pdf_white_frames(
                input_path=source, output_path=dest, threshold=240, dpi=300
            )


if __name__ == "__main__":
    main()
