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

# qt imports
from qt_core import *
from PySide6.QtMultimedia import QCamera, QMediaCaptureSession, QVideoFrame, QVideoSink
from PySide6.QtMultimediaWidgets import QVideoWidget

# araviq6 imports
from araviq6 import VideoFrameWorker, VideoFrameProcessor

class FlipWorker(VideoFrameWorker):
    def processArray(self, array: np.ndarray) -> np.ndarray:
        return cv2.flip(array, 1)  # Flip the frame horizontally

class CameraHandler(QObject):
    def __init__(self, parent=None):
        super().__init__(parent)
        self._camera = QCamera()
        self._capture_session = QMediaCaptureSession()
        self._captureSession = QMediaCaptureSession()
        self._cameraVideoSink = QVideoSink()
        self._frameProcessor = VideoFrameProcessor()      
        self._flipWorker = FlipWorker()  
        self._videoWidget = QVideoWidget()

        # setup the pipeline
        self._frameProcessor.videoFrameProcessed.connect(self.displayVideoFrame)
        self._frameProcessor.setWorker(self._flipWorker)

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

'''
# this function was used for testing the camera feed, but it is not currently used in the main application.

def get_camera():
    # Open the default camera (usually the first camera)
    cap = cv2.VideoCapture(0)  # Change the index if you have multiple cameras

    if not cap.isOpened():
        print("Error: Could not open camera.")
        sys.exit()
    else:
        print("Camera opened successfully.")
        
    ret, frame = cap.read() # get the first frame
    
    while True:
        ret, frame = cap.read() # inside the loop, keep reloading the frames

        if not ret:
            print("Error: Could not read frame from camera.")
            break

        # Press 'q' to exit the loop and close the camera feed
        if cv2.waitKey(1) & 0xFF == ord('q'): 
            break
        else:
            print("Error: Could not read frame from camera.")

    cap.release()  # Release the camera when done
'''  