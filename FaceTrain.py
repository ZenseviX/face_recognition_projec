import cv2
import os

cap = cv2.VideoCapture(0)

def get_face(draw_roi=True):
    ret, frame = cap.read()
    if not ret or frame is None:
        raise RuntimeError("อ่านภาพจากกล้องไม่ได้")

    frame = cv2.flip(frame, 1)
    height, width = frame.shape[:2]
    roi_width = max(1, int(width * 0.4))
    roi_height = max(1, int(height * 0.55))
    x1 = (width - roi_width) // 2
    y1 = (height - roi_height) // 2
    x2, y2 = x1 + roi_width, y1 + roi_height

    if draw_roi:
        cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 0, 255), 2)
    face = cv2.cvtColor(frame[y1:y2, x1:x2], cv2.COLOR_BGR2GRAY)
    return frame, face

if __name__ == "__main__":
    members = [
        '6752300631_Supakon',
        '6752300615_Kawin',
        '6752300704_Kittiphat',
    ]
    current_member = members[2]
    data_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'data')
    name = os.path.join(data_dir, current_member)
    os.makedirs(name, exist_ok=True)
    i = 1
    while os.path.exists(os.path.join(name, f'{i}.jpg')):
        i += 1
    while True:
        frame, face = get_face()
        cv2.imshow('frame', frame)
        cv2.imshow('face', face)
        if cv2.waitKey(1) & 0xFF == ord('s'):
            cv2.imwrite(os.path.join(name, f'{i}.jpg'), face)
            print(f"บันทึกภาพที่: {i}")
            i += 1
