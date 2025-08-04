from pathlib import Path

import click

import crop_frames.cropper as cropper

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
    cropper.crop_white_frame_from_path(
        input_path=source, output_path=dest, threshold=240
    )


if __name__ == "__main__":
    main()
