from manager import Manager
from message_box import MessageBox
from underline_pen import UnderLinePen

manager = Manager()
manager.register("message_box", MessageBox("/"))
manager.register("underline_pen", UnderLinePen("~"))
message_box = manager.create("message_box")
under_line_pen = manager.create("underline_pen")

message_box.use("Hello World Message Box")
under_line_pen.use("Hello World Under line")