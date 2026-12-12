from bat import FinishBat
from util import default_svg_options

if __name__ == "__main__":
    # First, create the bat which will generate the model.
    bat = FinishBat()
    # Next, export a DXF file.
    #
    # A DXF file is a 2d drawing file, which are accepted by manufacturers to
    # guide their cutting equipment, like CNC and laser cutters.
    bat.bat_2d.export("finish.dxf")
    # SVG files are vector drawings. The next export will export an outline,
    # which you can feed to a braille embosser, multiline braille display like
    # the Monarch, or view in any web browser.
    bat.bat_2d.export(
        "finish.svg",
        # These options will render the SVG as a top-down view.
        opt=default_svg_options,
    )
    # Store a 3-D model.
    model = bat.bat
    # In order to fit a 300 mm bat on a 256 mm print bed, we rotate it by 45 °.
    model = model.rotate((0, 0, 0), (0, 0, 1), 45)
    # Export the rotated model for printing by a 3-D printer.
    #
    # You could change the file extension to `.stl` for a lower quality - but
    # possibly more widely accepted - file.
    model.export("finish_bat.step")
