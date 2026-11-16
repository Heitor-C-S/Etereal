# //////////////////// 
#
# File name: camera_handler.py
# By: Heitor Santana - HCS
#
# ////////////////////

#main imports
import sys
import cv2
import numpy as np
import time 

# qt imports
from qt_core import *
from PySide6.QtMultimedia import QCamera, QMediaCaptureSession, QVideoFrame, QVideoSink
from PySide6.QtMultimediaWidgets import QVideoWidget

# araviq6 import
from araviq6 import VideoFrameWorker, VideoFrameProcessor

# import hand tracker
from app.hand_tracker import *

class ProcessWorker(VideoFrameWorker):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.tracker = HandTracker(num_hands=2, min_confidence=0.7)

    def processArray(self, array: np.ndarray) -> np.ndarray:
        
        flipped_frame = cv2.flip(array, 1)  # Flip the frame horizontally
        tracked_frame = self.tracker.process_frame(flipped_frame, draw=True)
        return tracked_frame
        
        
class CameraHandler(QObject):
    def __init__(self, parent=None):
        super().__init__(parent)
        self._camera = QCamera()
        self._capture_session = QMediaCaptureSession()
        self._cameraVideoSink = QVideoSink()
        self._frameProcessor = VideoFrameProcessor()      
        self._processWorker = ProcessWorker()  
        self._videoWidget = QVideoWidget()

        # setup the pipeline
        self._frameProcessor.videoFrameProcessed.connect(self.displayVideoFrame)
        self._frameProcessor.setWorker(self._processWorker)

        self._capture_session.setCamera(self._camera)
        self._capture_session.setVideoSink(self._cameraVideoSink)
        self._cameraVideoSink.videoFrameChanged.connect(
            self._frameProcessor.processVideoFrame
        )

        print("Starting camera...")
        self._camera.start()

    @Slot(QVideoFrame)
    def displayVideoFrame(self, frame: QVideoFrame):
        self._videoWidget.videoSink().setVideoFrame(frame)
        

    def closeEvent(self):
        self._frameProcessor.stop()
        self._camera.stop()
