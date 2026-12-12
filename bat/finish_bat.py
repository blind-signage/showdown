from dataclasses import dataclass

import cadquery as cq


@dataclass(frozen=True)
class FinishBat:
    """A model for a finish-style showdown bat.

    These bats are basically a rounded rectangle, with a thin tang protruding
    from one end, to which you can affix a handle.

    The tang has 2 screw holes, one close to the blade, and the other much
    closer to the heel of the bat.

    This model is fully parametric, so you can resize the bat at will.
    """

    blade_length: float = 199
    """The length of the blade.

    It is slightly shorter than the 200 mm maximum to allow for manufacturing
    tolerances.
    """

    blade_width: float = 74
    """The width of the blade.

    It is slightly narrower than the 75 mm maximum to allow for manufacturing
    tolerances.
    """

    handle_length: float = 100
    """The length of the handle."""

    handle_width: float = 28
    """The width of the handle.

    The maximum allowed is 40 mm, but I modelled this bad using the dimensions
    found on the popular Milo brand, and they also have 28 mm wide handles.
    """

    screw_hole_offset: float = 12
    """The distance between the ends of the handle and the centre of the screw
    holes.
    """

    screw_hole_diameter: float = 4.5
    """The Diameter of the screw holes.

    The manufacturer I use cannot do holes any smaller than 4.5 mm, and 4.5 mm
    fits an m4 bolt with no movement.
    """

    blade_radii: float = 25
    """How much to round the corners of the blade.

    If you want a more rounded blade (like those found on the brilliant Goal
    Getter bats from showdownsupply.com, use a value close to half the blade
    width: `blade_width / 2 * 0.9`.

    So, if `blade_width` is `74`, use a value just less than `36`, so `35`, or
    `35.8`.
    """

    handle_radii: float = 2
    """How much to round the heel of the bat.

    You could opt not to round the ends, but then you end up with sharp 90 °
    corners.
    """

    thickness: float = 4
    """How thick this bat should be.

    The thickness is only useful when 3-D printing the blade for testing.
    """

    @property
    def handle(self) -> cq.Workplane:
        """The handle of the bat.

        This function returns the tang, but does not translate it into place.
        """
        half_handle_width = self.handle_width / 2
        half_thickness = self.thickness / 2
        return (
            cq.Workplane("XY")
            .box(
                self.handle_length,
                self.handle_width,
                self.thickness,
                centered=False,
            )
            .edges("|Z and >X")
            .fillet(self.handle_radii)
        ).cut(
            cq.Workplane("XY")
            .pushPoints(
                [
                    (
                        self.screw_hole_offset,
                        half_handle_width,
                        half_thickness,
                    ),
                    (
                        self.handle_length - self.screw_hole_offset,
                        half_handle_width,
                        half_thickness,
                    ),
                ]
            )
            .cylinder(
                self.thickness * 2,
                self.screw_hole_diameter / 2,
            )
        )

    @property
    def blade(self) -> cq.Workplane:
        """The blade of the bat.

        This function simply returns the blade portion, with no handle tang
        attached.
        """
        model = (
            cq.Workplane("XY")
            .box(
                self.blade_length,
                self.blade_width,
                self.thickness,
                centered=False,
            )
            .edges("|Z")
            .fillet(self.blade_radii)
        )
        # Fillet the edges, to simulate a sanded finish.
        model = model.edges("<Z or >Z").fillet(self.thickness / 2 * 0.9)
        return model

    @property
    def bat(self) -> cq.Workplane:
        """A full bat.

        This function returns a full bat: a blade with attached handle tang.
        """
        half_blade_width = self.blade_width / 2
        handle_start_y = half_blade_width - self.handle_width / 2
        # Because the blade gets filleted, we need to model in a join to cover
        # the fillet where the blade meets the handle.
        #
        # Without this, the handle would only be held on by less than 1 mm of
        # material.
        handle_join = cq.Workplane("XY").box(
            self.thickness * 2,
            self.handle_width,
            self.thickness,
            centered=(True, True, False),
        )
        return self.blade.union(
            self.handle.translate((self.blade_length, handle_start_y, 0))
        ).union(
            handle_join.translate(
                (self.blade_length, half_blade_width, 0),
            )
        )

    @property
    def bat_2d(self) -> cq.Workplane:
        """Return a 2d version of `bat`.

        This function generates the 2-D model which you can put through a CNC or
        laser cutter.
        """
        return self.bat.section(self.thickness / 2)
