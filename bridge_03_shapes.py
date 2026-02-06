"""
BRIDGE PATTERN - Shape Rendering Example

Scenario: You have different shapes (Circle, Square, Triangle)
and different ways to render them (Vector, Raster, ASCII).

The Bridge pattern separates:
- WHAT to draw (shapes) - Abstraction
- HOW to draw (renderers) - Implementation
"""

# ============================================================
# IMPLEMENTATION HIERARCHY (How to render)
# ============================================================

class Renderer:
    """Implementation interface - HOW to render"""
    def render_circle(self, radius):
        raise NotImplementedError()

    def render_square(self, side):
        raise NotImplementedError()

    def render_triangle(self, base, height):
        raise NotImplementedError()


class VectorRenderer(Renderer):
    """Concrete Implementation - Render as vector graphics (SVG)"""
    def render_circle(self, radius):
        return f'<circle r="{radius}" />'

    def render_square(self, side):
        return f'<rect width="{side}" height="{side}" />'

    def render_triangle(self, base, height):
        return f'<polygon points="0,{height} {base/2},0 {base},{height}" />'


class RasterRenderer(Renderer):
    """Concrete Implementation - Render as raster graphics (pixels)"""
    def render_circle(self, radius):
        return f'Drawing circle with {radius}px radius using pixel array'

    def render_square(self, side):
        return f'Drawing {side}x{side}px square, filling pixels'

    def render_triangle(self, base, height):
        return f'Drawing triangle ({base}px base, {height}px height) pixel by pixel'


class ASCIIRenderer(Renderer):
    """Concrete Implementation - Render as ASCII art"""
    def render_circle(self, radius):
        # Simple ASCII circle representation
        if radius <= 2:
            return "  *  \n *** \n  *  "
        else:
            return "   ***   \n  *   *  \n *     * \n  *   *  \n   ***   "

    def render_square(self, side):
        if side <= 3:
            return "***\n* *\n***"
        else:
            return "*****\n*   *\n*   *\n*   *\n*****"

    def render_triangle(self, base, height):
        if height <= 3:
            return "  *  \n *** \n*****"
        else:
            return "    *    \n   ***   \n  *****  \n ******* \n*********"


class ThreeDRenderer(Renderer):
    """Concrete Implementation - Render as 3D objects"""
    def render_circle(self, radius):
        return f'Creating 3D sphere with radius {radius} units'

    def render_square(self, side):
        return f'Creating 3D cube with side {side} units'

    def render_triangle(self, base, height):
        return f'Creating 3D pyramid (base: {base}, height: {height})'


# ============================================================
# ABSTRACTION HIERARCHY (What to draw)
# ============================================================

class Shape:
    """Abstraction - WHAT shape to draw"""
    def __init__(self, renderer):
        self.renderer = renderer  # Bridge to implementation

    def draw(self):
        raise NotImplementedError()

    def resize(self, factor):
        raise NotImplementedError()


class Circle(Shape):
    """Refined Abstraction - Circle"""
    def __init__(self, renderer, radius):
        super().__init__(renderer)
        self.radius = radius

    def draw(self):
        result = self.renderer.render_circle(self.radius)
        return f"Circle (radius={self.radius}):\n{result}"

    def resize(self, factor):
        self.radius *= factor
        return f"Circle resized to radius={self.radius}"


class Square(Shape):
    """Refined Abstraction - Square"""
    def __init__(self, renderer, side):
        super().__init__(renderer)
        self.side = side

    def draw(self):
        result = self.renderer.render_square(self.side)
        return f"Square (side={self.side}):\n{result}"

    def resize(self, factor):
        self.side *= factor
        return f"Square resized to side={self.side}"


class Triangle(Shape):
    """Refined Abstraction - Triangle"""
    def __init__(self, renderer, base, height):
        super().__init__(renderer)
        self.base = base
        self.height = height

    def draw(self):
        result = self.renderer.render_triangle(self.base, self.height)
        return f"Triangle (base={self.base}, height={self.height}):\n{result}"

    def resize(self, factor):
        self.base *= factor
        self.height *= factor
        return f"Triangle resized to base={self.base}, height={self.height}"


# ============================================================
# CLIENT CODE
# ============================================================

class DrawingApplication:
    """Application that uses shapes with different renderers"""
    def __init__(self):
        self.shapes = []

    def add_shape(self, shape):
        self.shapes.append(shape)

    def render_all(self, title):
        print(f"\n{'=' * 60}")
        print(f"{title:^60}")
        print(f"{'=' * 60}\n")

        for i, shape in enumerate(self.shapes, 1):
            print(f"{i}. {shape.draw()}\n")


if __name__ == "__main__":
    print("=== Bridge Pattern - Shape Rendering ===\n")

    # Scenario 1: Vector Graphics
    print("SCENARIO 1: Rendering shapes as SVG (Vector)")
    vector_app = DrawingApplication()
    vector_renderer = VectorRenderer()

    vector_app.add_shape(Circle(vector_renderer, 5))
    vector_app.add_shape(Square(vector_renderer, 10))
    vector_app.add_shape(Triangle(vector_renderer, 8, 6))

    vector_app.render_all("Vector Graphics Rendering")

    # Scenario 2: Raster Graphics
    print("\nSCENARIO 2: Rendering shapes as Raster (Pixels)")
    raster_app = DrawingApplication()
    raster_renderer = RasterRenderer()

    raster_app.add_shape(Circle(raster_renderer, 50))
    raster_app.add_shape(Square(raster_renderer, 100))
    raster_app.add_shape(Triangle(raster_renderer, 80, 60))

    raster_app.render_all("Raster Graphics Rendering")

    # Scenario 3: ASCII Art
    print("\nSCENARIO 3: Rendering shapes as ASCII Art")
    ascii_app = DrawingApplication()
    ascii_renderer = ASCIIRenderer()

    ascii_app.add_shape(Circle(ascii_renderer, 3))
    ascii_app.add_shape(Square(ascii_renderer, 5))
    ascii_app.add_shape(Triangle(ascii_renderer, 5, 4))

    ascii_app.render_all("ASCII Art Rendering")

    # Scenario 4: 3D Rendering
    print("\nSCENARIO 4: Rendering shapes in 3D")
    three_d_app = DrawingApplication()
    three_d_renderer = ThreeDRenderer()

    circle_3d = Circle(three_d_renderer, 10)
    square_3d = Square(three_d_renderer, 15)

    three_d_app.add_shape(circle_3d)
    three_d_app.add_shape(square_3d)

    three_d_app.render_all("3D Rendering")

    # Scenario 5: Runtime switching
    print("\nSCENARIO 5: Runtime Renderer Switching")
    print("=" * 60)

    shape = Circle(vector_renderer, 7)
    print(f"Original (Vector): {shape.draw()}\n")

    # Switch renderer at runtime!
    shape.renderer = ascii_renderer
    print(f"Switched to ASCII: {shape.draw()}\n")

    shape.renderer = three_d_renderer
    print(f"Switched to 3D: {shape.draw()}\n")

    print("\n" + "=" * 60)
    print("🔑 KEY BENEFITS:")
    print("=" * 60)
    print("\n1. Add new shapes without changing renderers")
    print("2. Add new renderers without changing shapes")
    print("3. Mix any shape with any renderer")
    print("4. Can switch renderers at runtime")
    print("5. Shapes don't know HOW they're rendered")
    print("6. Renderers don't know WHAT they're rendering")
