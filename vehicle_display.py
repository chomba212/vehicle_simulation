import tkinter as tk
from tkinter import Canvas, Button, Frame
import random
import math

class VehicleRoseDisplay:
    def __init__(self, root):
        self.root = root
        self.root.title("Multi-Vehicle Animation Showcase (Facing Right)")
        self.root.geometry("900x750")
        
        self.vehicle_type = "Car"
        self.rose_colors = []
        
        # Track independent click cycles for each vehicle category
        self.car_cycle = 0
        self.truck_cycle = 0
        self.suv_cycle = 0
        
        # Track active rendering positions and states
        self.current_x = 120
        self.target_parking_x = 120
        self.animating = False
        self.active_category = "Car"
        self.active_index = 0
        
        # Comprehensive Database of unique vehicles
        self.vehicle_database = {
            "Car": [
                {"make": "Toyota", "model": "Camry", "mileage": "24,500 mi", "price": "$26,400", "capacity": "5 Passengers", "color": "#224057", "style": "standard"},
                {"make": "BMW", "model": "3 Series", "mileage": "11,200 mi", "price": "$43,800", "capacity": "5 Passengers", "color": "#A01A1A", "style": "sport"},
                {"make": "Mercedes-Benz", "model": "E-Class", "mileage": "5,600 mi", "price": "$62,300", "capacity": "5 Passengers", "color": "#4A4A4A", "style": "luxury"}
            ],
            "Truck": [
                {"make": "Isuzu", "model": "Forward Box Lorry", "mileage": "45,200 mi", "price": "$68,500", "capacity": "3 Crew (7.5t)", "color": "#E5E5EA", "style": "box"},
                {"make": "Scania", "model": "P-Series Tipper", "mileage": "82,100 mi", "price": "$124,000", "capacity": "2 Crew (15t)", "color": "#D32F2F", "style": "tipper"},
                {"make": "Volvo", "model": "FH16 Globetrotter", "mileage": "120,000 mi", "price": "$165,000", "capacity": "2 Bed Cab (44t)", "color": "#162C57", "style": "semi"}
            ],
            "SUV": [
                {"make": "Honda", "model": "CR-V", "mileage": "12,100 mi", "price": "$31,900", "capacity": "5 Passengers", "color": "#227093", "style": "compact"},
                {"make": "Jeep", "model": "Grand Cherokee", "mileage": "18,400 mi", "price": "$45,500", "capacity": "5 Passengers", "color": "#1B4F72", "style": "offroad"},
                {"make": "Range Rover", "model": "Sport", "mileage": "9,200 mi", "price": "$83,000", "capacity": "7 Passengers", "color": "#2C3E50", "style": "premium"}
            ]
        }
        
        # Create UI Layout
        main_frame = Frame(root)
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        self.canvas = Canvas(main_frame, width=900, height=600, bg="lightyellow")
        self.canvas.pack(fill=tk.BOTH, expand=True)
        
        button_frame = Frame(main_frame)
        button_frame.pack(fill=tk.X, padx=10, pady=10)
        
        self.btn_car = Button(button_frame, text="Saloon", command=self.on_car_click, bg="lightblue", font=("Arial", 12), width=15)
        self.btn_car.pack(side=tk.LEFT, padx=5)
        
        self.btn_truck = Button(button_frame, text="Trucks", command=self.on_truck_click, bg="lightgreen", font=("Arial", 12), width=15)
        self.btn_truck.pack(side=tk.LEFT, padx=5)
        
        self.btn_suv = Button(button_frame, text="SUVs", command=self.on_suv_click, bg="lightyellow", font=("Arial", 12), width=15)
        self.btn_suv.pack(side=tk.LEFT, padx=5)
        
        self.init_colors()
        self.refresh_scene_frame()
        
    def init_colors(self):
        """Pre-populate flower colors"""
        self.rose_colors = [(220, 20, 60), (255, 0, 0), (180, 0, 0), (255, 105, 180), (255, 20, 147), (199, 21, 133)]
        random.shuffle(self.rose_colors)
    
    def rgb_to_hex(self, rgb):
        return "#{:02x}{:02x}{:02x}".format(rgb[0], rgb[1], rgb[2])

    def draw_realistic_wheel(self, cx, cy, radius, is_heavy=False, is_sport=False):
        self.canvas.create_oval(cx - radius, cy - radius, cx + radius, cy + radius, fill="#1A1A1A", outline="#2D2D2D", width=2)
        rim_r = radius * (0.50 if is_heavy else (0.70 if is_sport else 0.60))
        rim_fill = "#A8A8A8" if is_sport else ("#4A4A4C" if is_heavy else "#D1D1D6")
        self.canvas.create_oval(cx - rim_r, cy - rim_r, cx + rim_r, cy + rim_r, fill=rim_fill, outline="#8E8E93", width=1.5)
        
        if is_heavy:
            for i in range(8):
                angle = math.radians(i * 45)
                lx = cx + (rim_r - 3) * math.cos(angle)
                ly = cy + (rim_r - 3) * math.sin(angle)
                self.canvas.create_oval(lx-1, ly-1, lx+1, ly+1, fill="#AEAEB2")
        else:
            spokes = 10 if is_sport else 6
            for i in range(spokes):
                angle = math.radians(i * (360/spokes))
                sx = cx + rim_r * math.cos(angle)
                sy = cy + rim_r * math.sin(angle)
                self.canvas.create_line(cx, cy, sx, sy, fill="#FFFFFF" if is_sport else "#8E8E93", width=1.5)

    def draw_car(self, x, y, spec):
        """Draw dynamic car styles facing RIGHT"""
        color_hex = spec["color"]
        style = spec["style"]
        
        # Shadow
        self.canvas.create_oval(x - 5, y + 95, x + 235, y + 107, fill="#1C1C1E", outline="")
        
        roof_height = 25 if style == "sport" else (28 if style == "luxury" else 30)
        front_drop = x + 40 if style == "sport" else x + 35
        
        # Body profile flipped to face right
        body_points = [
            x, y + 95,            # Rear low underbody
            x + 5, y + 60,        # Trunk line
            x + 30, y + 55,       # Rear windshield base
            x + 80, y + roof_height, # Roof start
            x + 160, y + roof_height,# Roof front drop
            x + 195, y + 58,      # Hood start
            x + 225, y + 60,      # Front grille upper
            x + 230, y + 75,      # Front bumper edge
            x + 225, y + 95,      # Front low spoiler
            x + 185, y + 95,      # Front underbody wheel arch
            x + 45, y + 95        # Rear underbody wheel arch
        ]
        self.canvas.create_polygon(body_points, fill=color_hex, outline="black", width=1.5, smooth=True)
        
        # Windows facing right
        glass_color = "#A3C1AD" if style != "sport" else "#2F4F4F"
        self.canvas.create_polygon([x + 50, y + 55, x + 120, y + 33, x + 120, y + 55], fill=glass_color)
        self.canvas.create_polygon([x + 124, y + 33, x + 160, y + 35, x + 158, y + 55, x + 124, y + 55], fill=glass_color)

        # Grille Overlays on the right side
        if style == "sport": # BMW Kidney Grille Mock
            self.canvas.create_oval(x+218, y+62, x+228, y+70, fill="#1C1C1E", outline="silver")
            self.canvas.create_oval(x+208, y+62, x+218, y+70, fill="#1C1C1E", outline="silver")
        elif style == "luxury": # Mercedes Grille Mock
            self.canvas.create_rectangle(x+212, y+60, x+228, y+72, fill="#AEAEB2", outline="white")
            self.canvas.create_line(x+220, y+60, x+220, y+72, fill="white")

        # Headlight (Right) and Taillight (Left)
        self.canvas.create_polygon([x+222, y+62, x+230, y+65, x+226, y+72, x+216, y+70], fill="#FFFDE7", outline="#FFD60A")
        self.canvas.create_polygon([x, y+62, x+8, y+63, x+10, y+72, x+2, y+70], fill="#FF453A", outline="#FF3B30")

        # Wheels
        self.draw_realistic_wheel(x + 55, y + 90, 20, is_sport=(style == "sport"))
        self.draw_realistic_wheel(x + 180, y + 90, 20, is_sport=(style == "sport"))

    def draw_truck(self, x, y, spec):
        """Draw dynamic truck architectures facing RIGHT"""
        color_hex = spec["color"]
        style = spec["style"]
        
        self.canvas.create_oval(x - 10, y + 100, x + 260, y + 112, fill="#1C1C1E", outline="")
        self.canvas.create_rectangle(x + 15, y + 85, x + 245, y + 98, fill="#2C2C2E", outline="")

        if style == "box": # Standard Cargo Lorry (Cab on right)
            self.canvas.create_rectangle(x + 10, y + 5, x + 185, y + 88, fill="#E5E5EA", outline="#AEAEB2", width=2)
            for lx in range(x + 30, x + 180, 22):
                self.canvas.create_line(lx, y + 6, lx, y + 87, fill="#D1D1D6")
        elif style == "tipper": # Tipper Frame (Bed on left)
            self.canvas.create_polygon([x+15, y+25, x+185, y+25, x+185, y+88, x+15, y+88], fill="#7A7A7A", outline="black")
            self.canvas.create_rectangle(x+25, y+10, x+165, y+25, fill="#2C2C2E") 
        elif style == "semi": # Semi Tractor Deck (Fifth-wheel setup on left)
            self.canvas.create_rectangle(x + 95, y + 10, x + 180, y + 88, fill=color_hex, outline="black") 
            self.canvas.create_rectangle(x + 15, y + 65, x + 90, y + 88, fill="#7A7A7A") 

        # Forward Control Cabin shifted completely to the Right Side
        cab_h = 0 if style == "semi" else 15
        cab_points = [x + 185, y + cab_h, x + 252, y + cab_h, x + 252, y + 88, x + 185, y + 88]
        self.canvas.create_polygon(cab_points, fill=color_hex, outline="black")
        
        # Windows flipped right
        self.canvas.create_rectangle(x + 187, y + cab_h + 10, x + 220, y + 48, fill="#99B4C4")
        self.canvas.create_rectangle(x + 225, y + cab_h + 10, x + 247, y + 48, fill="#99B4C4")

        # Headlamps and Bumper details on right side
        self.canvas.create_rectangle(x + 235, y + 74, x + 252, y + 88, fill="#3A3A3C", outline="#1C1C1E")
        self.canvas.create_rectangle(x + 242, y + 76, x + 250, y + 82, fill="#FFFDE7", outline="")

        # Wheels configuration (Steer axle on right, drive axles on left)
        self.draw_realistic_wheel(x + 40, y + 90, 22, is_heavy=True)  
        self.draw_realistic_wheel(x + 78, y + 90, 22, is_heavy=True) 
        self.draw_realistic_wheel(x + 215, y + 90, 22, is_heavy=True)

    def draw_suv(self, x, y, spec):
        """Draw structural SUV bodies facing RIGHT"""
        color_hex = spec["color"]
        style = spec["style"]
        
        self.canvas.create_oval(x - 10, y + 100, x + 240, y + 112, fill="#1C1C1E", outline="")

        roof_y = 15 if style == "premium" else 20
        front_x = 225 if style == "premium" else 222

        # Geometry lines inverted to point right
        suv_points = [
            x, y + 95,                    # Rear low
            x + 5, y + 45,                # Tailgate
            x + 20, y + roof_y,           # Rear D-Pillar Roof
            x + 165, y + roof_y,          # Front A-Pillar Roof
            x + 195, y + 45,              # Hood line flat
            x + front_x, y + 48,          # Front upper grille
            x + front_x + 5, y + 80,      # Bumper front fascia
            x + front_x, y + 95,          # Front under air dam
            x + 185, y + 95,              # Front tire arch under
            x + 50, y + 95                # Rear tire arch under
        ]
        self.canvas.create_polygon(suv_points, fill=color_hex, outline="black", smooth=True if style=="compact" else False)

        # Windows layout pointed right
        glass = "#222222" if style == "premium" else "#99B4C4"
        self.canvas.create_polygon([x+15, y+24, x+60, y+24, x+60, y+48, x+20, y+48], fill=glass)
        self.canvas.create_polygon([x+64, y+24, x+110, y+24, x+110, y+48, x+64, y+48], fill=glass)
        self.canvas.create_polygon([x+114, y+24, x+156, y+25, x+154, y+48, x+114, y+48], fill=glass)

        # Offroad Grill Lines on right front face
        if style == "offroad":
            for gi in range(5, 25, 4):
                self.canvas.create_line(x+218, y+52+gi//2, x+224, y+52+gi//2, fill="black", width=2)

        # Front headlight right / Tail light left
        self.canvas.create_rectangle(x + front_x - 5, y + 50, x + front_x + 3, y + 60, fill="#E5E5EA", outline="yellow")
        self.canvas.create_line(x, y + 45, x + 8, y + 45, fill="red", width=4)

        # Wheels
        self.draw_realistic_wheel(x + 55, y + 92, 22, is_sport=(style == "premium"))
        self.draw_realistic_wheel(x + 180, y + 92, 22, is_sport=(style == "premium"))

    def draw_rose(self, x, y, petal_color_idx):
        stem_color = self.rgb_to_hex((34, 139, 34))
        self.canvas.create_line(x, y, x, y + 50, fill=stem_color, width=3)
        leaf_hex = self.rgb_to_hex((0, 100, 0))
        self.canvas.create_polygon(x - 8, y + 15, x - 18, y + 10, x - 12, y + 25, fill=leaf_hex)
        petal_color = self.rose_colors[petal_color_idx % len(self.rose_colors)]
        petal_hex = self.rgb_to_hex(petal_color)
        self.canvas.create_oval(x - 10, y - 10, x + 10, y + 10, fill=petal_hex, outline="darkred")
        
        for angle in range(0, 360, 45):
            rad = math.radians(angle)
            self.canvas.create_oval(x + 14*math.cos(rad) - 6, y + 14*math.sin(rad) - 6, x + 14*math.cos(rad) + 6, y + 14*math.sin(rad) + 6, fill=petal_hex)

    def draw_environment(self):
        self.canvas.create_rectangle(0, 0, 900, 100, fill="lightblue", outline="")
        self.canvas.create_rectangle(0, 100, 900, 250, fill="#3A3A3C", outline="")
        self.canvas.create_line(0, 105, 900, 105, fill="white", width=2)
        self.canvas.create_line(0, 245, 900, 245, fill="white", width=2)
        for x in range(20, 900, 60):
            self.canvas.create_line(x, 175, x + 30, 175, fill="yellow", width=3)
        self.canvas.create_rectangle(0, 250, 900, 600, fill="#556B2F", outline="")

    def refresh_scene_frame(self):
        """Redraws canvas matching Right-facing coordinates updates"""
        self.canvas.delete("all")
        self.draw_environment()
        
        spec_profile = self.vehicle_database[self.active_category][self.active_index]
        
        if self.active_category == "Car":
            self.draw_car(self.current_x, 110, spec_profile)
        elif self.active_category == "Truck":
            self.draw_truck(self.current_x - 10, 85, spec_profile)
        elif self.active_category == "SUV":
            self.draw_suv(self.current_x, 100, spec_profile)
            
        # Specs Panel Box Rendering
        box_x1, box_y1, box_x2, box_y2 = 450, 45, 770, 215
        self.canvas.create_rectangle(box_x1, box_y1, box_x2, box_y2, fill="#F5F5F7", outline="#D1D1D6", width=2)
        self.canvas.create_rectangle(box_x1, box_y1, box_x2, box_y1 + 30, fill="#E5E5EA", outline="")
        self.canvas.create_text((box_x1 + box_x2) // 2, box_y1 + 15, text="VEHICLE SPECIFICATIONS", font=("Arial", 11, "bold"))
        
        labels_y = [box_y1 + 45, box_y1 + 70, box_y1 + 95, box_y1 + 120, box_y1 + 145]
        self.canvas.create_text(box_x1 + 20, labels_y[0], text="Make:", font=("Arial", 11, "bold"), anchor="w")
        self.canvas.create_text(box_x1 + 140, labels_y[0], text=spec_profile["make"], font=("Arial", 11), anchor="w")
        
        self.canvas.create_text(box_x1 + 20, labels_y[1], text="Model:", font=("Arial", 11, "bold"), anchor="w")
        self.canvas.create_text(box_x1 + 140, labels_y[1], text=spec_profile["model"], font=("Arial", 11), anchor="w")
        
        self.canvas.create_text(box_x1 + 20, labels_y[2], text="Mileage:", font=("Arial", 11, "bold"), anchor="w")
        self.canvas.create_text(box_x1 + 140, labels_y[2], text=spec_profile["mileage"], font=("Arial", 11), anchor="w")
        
        self.canvas.create_text(box_x1 + 20, labels_y[3], text="Capacity:", font=("Arial", 11, "bold"), anchor="w")
        self.canvas.create_text(box_x1 + 140, labels_y[3], text=spec_profile["capacity"], font=("Arial", 11), anchor="w")
        
        self.canvas.create_text(box_x1 + 20, labels_y[4], text="Price:", font=("Arial", 11, "bold"), anchor="w")
        self.canvas.create_text(box_x1 + 140, labels_y[4], text=spec_profile["price"], font=("Arial", 11, "bold"), anchor="w", fill="#D32F2F")
        
        for idx, px in enumerate([100, 220, 340, 460, 580, 700]):
            self.draw_rose(px, 350, idx)
            
        self.canvas.create_text(450, 25, text=f"{spec_profile['make']} {spec_profile['model']}", font=("Arial", 16, "bold"), fill="darkblue")

    def animate_transition(self, next_category, next_index):
        self.animating = True
        self.set_buttons_state(tk.DISABLED)
        self.run_exit_drive(next_category, next_index)

    def run_exit_drive(self, next_cat, next_idx):
        """Stage 1: Old right-facing car accelerates forward to the right off screen edge"""
        if self.current_x < 950:
            self.current_x += 25  
            self.refresh_scene_frame()
            self.root.after(15, lambda: self.run_exit_drive(next_cat, next_idx))
        else:
            self.active_category = next_cat
            self.active_index = next_idx
            self.current_x = -260  # Enters from left, facing right forward
            self.run_entrance_drive()

    def run_entrance_drive(self):
        """Stage 2: New right-facing car rolls forward into position from left side"""
        if self.current_x < self.target_parking_x:
            self.current_x += 20
            if self.current_x > self.target_parking_x:
                self.current_x = self.target_parking_x
            self.refresh_scene_frame()
            self.root.after(15, self.run_entrance_drive)
        else:
            self.animating = False
            self.set_buttons_state(tk.NORMAL)

    def set_buttons_state(self, state_val):
        self.btn_car.config(state=state_val)
        self.btn_truck.config(state=state_val)
        self.btn_suv.config(state=state_val)

    def on_car_click(self):
        if self.animating: return
        self.car_cycle = (self.car_cycle + 1) % 3
        self.animate_transition("Car", self.car_cycle)
    
    def on_truck_click(self):
        if self.animating: return
        self.truck_cycle = (self.truck_cycle + 1) % 3
        self.animate_transition("Truck", self.truck_cycle)
    
    def on_suv_click(self):
        if self.animating: return
        self.suv_cycle = (self.suv_cycle + 1) % 3
        self.animate_transition("SUV", self.suv_cycle)

def main():
    root = tk.Tk()
    app = VehicleRoseDisplay(root)
    root.mainloop()

if __name__ == "__main__":
    main()