from krita import *
from PyQt5 import QtCore


class Scaler(Extension):
    def __init__(self, parent):
        super().__init__(parent)

    def setup(self):
        pass

    def createActions(self, window):
        center_action = window.createAction(
            "center_layer_action", "Center Active Layer", "tools/scripts"
        )
        scale_action = window.createAction(
            "scale_layer_to_image_action",
            "Scale Layer to Image",
            "tools/scripts",
        )
        fit_action = window.createAction(
            "fit_layer_to_image_action",
            "Fit Layer to Image",
            "tools/scripts",
        )
        center_action.triggered.connect(self.center_layer)
        scale_action.triggered.connect(self.scale_layer_to_image)
        fit_action.triggered.connect(self.fit_layer_to_image)

    def fit_layer_to_image(self):
        self.scale(False)
        self.center(True)

    def scale_layer_to_image(self):
        self.scale(True)

    def center_layer(self):
        self.center(True)

    def scale(self, refresh: bool = True):
        doc = Krita.instance().activeDocument()
        node = doc.activeNode()
        doc_width = doc.width()
        doc_height = doc.height()

        bounds = node.bounds()
        node_x = bounds.x()
        node_y = bounds.y()
        node_width = bounds.width()
        node_height = bounds.height()
        node_center = QPointF(node_x + node_width / 2, node_y + node_height / 2)

        width_scale = node_width / doc_width
        height_scale = node_height / doc_height

        scale_by = 1.0 / max(width_scale, height_scale)
        if scale_by != 1.0:
            new_width = int(node_width * scale_by)
            new_height = int(node_height * scale_by)
            node.scaleNode(node_center, new_width, new_height, "Bilinear")
        if refresh:
            doc.refreshProjection()

    def center(self, refresh: bool = True):
        doc = Krita.instance().activeDocument()
        node = doc.activeNode()

        bounds = node.bounds()

        old_x = bounds.x() - node.position().x()
        old_y = bounds.y() - node.position().y()

        new_x = int((doc.width() - bounds.width()) / 2)
        new_y = int((doc.height() - bounds.height()) / 2)

        dx = new_x - old_x
        dy = new_y - old_y

        node.move(dx, dy)
        if refresh:
            doc.refreshProjection()


Krita.instance().addExtension(Scaler(Krita.instance()))
