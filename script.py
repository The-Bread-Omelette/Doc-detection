import cv2
import numpy as np
import math

def get_intersection(line1, line2):
    rho1, theta1 = line1[0]
    rho2, theta2 = line2[0]
    A = np.array([[np.cos(theta1), np.sin(theta1)], [np.cos(theta2), np.sin(theta2)]])
    b = np.array([[rho1], [rho2]])
    try:
        x0, y0 = np.linalg.solve(A, b)
        return [int(x0), int(y0)]
    except:
        return None

camera = cv2.VideoCapture(0)

while True:
    is_working, img = camera.read()
    if not is_working:
        break

    output_img = img.copy()

    gray_img = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    blurred_img = cv2.GaussianBlur(gray_img, (5, 5), 0)
    edges = cv2.Canny(blurred_img, 75, 200)
    
    cv2.imshow("Hello",edges)
    
    lines = cv2.HoughLines(edges, 1, np.pi / 180, 150)
    
    if lines is not None:
        h_lines = []
        v_lines = []
        
        for line in lines:
            rho, theta = line[0]
            angle = theta * 180 / np.pi
            
            if abs(angle - 90) < 10:
                h_lines.append(line)
            elif abs(angle) < 10 or abs(angle - 180) < 10:
                v_lines.append(line)

        if len(h_lines) >= 2 and len(v_lines) >= 2:
            h_lines = sorted(h_lines, key=lambda x: x[0][0])
            v_lines = sorted(v_lines, key=lambda x: x[0][0])
            
            top = h_lines[0]
            bottom = h_lines[-1]
            left = v_lines[0]
            right = v_lines[-1]
            
            p1 = get_intersection(top, left)
            p2 = get_intersection(top, right)
            p3 = get_intersection(bottom, left)
            p4 = get_intersection(bottom, right)
            
            if p1 and p2 and p3 and p4:
                corners = np.array([p1, p2, p4, p3], dtype=np.int32)
                cv2.polylines(output_img, [corners], True, (0, 255, 0), 3)

    cv2.imshow("Dumbass", output_img)

    key = cv2.waitKey(1)
    if key == ord('q'):
        break

camera.release()
cv2.destroyAllWindows()