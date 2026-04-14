import datetime
import dudraw

def draw_clock():
    dudraw.set_pen_color(dudraw.BLACK)
    dudraw.set_font_size(50)
    while True:
        now = datetime.datetime.now()
        dudraw.clear()
        if now.hour >= 13:
            dudraw.text(0.5, 0.5, f"{now.hour - 12} : {now.minute} : {now.second}")
        else:
            dudraw.text(0.5, 0.5, f"{now.hour} : {now.minute} : {now.second}")
        dudraw.show(10)
def main():
    dudraw.set_canvas_size(400,400)
    draw_clock()
    

if __name__ == "__main__":
    main()