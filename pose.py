import cv2
from ultralytics import YOLO

# Load YOLOv8-Pose model
model = YOLO('yolov8n-pose.pt') 

def check_ppe_compliance(frame):
    results = model(frame)
    for r in results:
        keypoints = r.keypoints.xy[0] # [x, y] for 17 body points
        
        # Keypoint Mapping: 0=Nose, 5=L_Shoulder, 6=R_Shoulder, 9=L_Wrist, 10=R_Wrist
        head_point = keypoints[0]
        left_wrist = keypoints[9]
        right_wrist = keypoints[10]

        # FALL DETECTION LOGIC: 
        # Detect if head is lower than hips or if the angle is horizontal
        hip_center = (keypoints[11] + keypoints[12]) / 2
        if head_point[1] > hip_center[1]: # Head is below hips
            trigger_alarm("WORKER DOWN - POSSIBILE FALL")

        # GATE LOCK LOGIC:
        # Check for gear in specific ROIs (Simplified)
        if not is_gear_present_at(frame, head_point, "helmet"):
            lock_gate("Access Denied: Missing Helmet")