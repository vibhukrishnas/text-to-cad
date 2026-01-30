import ezdxf
from backend.schemas import DesignResponse, PipeComponent, ValveComponent, TankComponent
import os

class CADService:
    def __init__(self):
        pass

    def generate_dxf(self, design: DesignResponse, filename: str = "output.dxf") -> str:
        doc = ezdxf.new()
        msp = doc.modelspace()

        for comp in design.components:
            if isinstance(comp, PipeComponent):
                # Draw a line for the pipe center
                # ezdxf expects tuples of (x, y, z) or (x, y)
                start_point = comp.start
                end_point = comp.end
                
                msp.add_line(start_point, end_point, dxfattribs={'color': 1})
                
                # Add text label
                midpoint = (
                    (start_point[0] + end_point[0]) / 2,
                    (start_point[1] + end_point[1]) / 2,
                    (start_point[2] + end_point[2]) / 2
                )
                text = msp.add_text(f"Pipe {comp.id} - {comp.diameter}m", dxfattribs={'height': 0.1})
                text.set_placement(midpoint)

            elif isinstance(comp, ValveComponent):
                # Draw a Point or a small circle for valve
                # For 3D, we can create a circle on the XY plane for now
                msp.add_circle(comp.position, radius=0.2, dxfattribs={'color': 3})
                text = msp.add_text(f"Valve {comp.id}", dxfattribs={'height': 0.1})
                text.set_placement(comp.position)

            elif isinstance(comp, TankComponent):
                # Draw a circle for tank footprint
                # Center is (x, y, z)
                msp.add_circle((comp.center[0], comp.center[1]), radius=comp.radius, dxfattribs={'color': 5})
                
        output_dir = os.path.join(os.getcwd(), "generated_files")
        os.makedirs(output_dir, exist_ok=True)
        full_path = os.path.join(output_dir, filename)
        doc.saveas(full_path)
        return full_path
