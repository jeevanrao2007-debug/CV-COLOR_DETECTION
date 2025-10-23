import cv2
import pandas as pd

# --- Step 1: Set your image path ---
img_path = r"C:\Users\Rathi\Downloads\wall.jpg"  # change this!

# --- Step 2: Read the image ---
img = cv2.imread(img_path)
if img is None:
    print("⚠️ Could not read image. Check your path:", img_path)
    exit()
img = cv2.resize(img, (800, 600))

# --- Step 3: Load a reliable color dataset ---
# This dataset has columns: color_name, hex, R, G, B
url = "https://raw.githubusercontent.com/codebrainz/color-names/master/output/colors.csv"
colors = pd.read_csv(url)

# Check the first few columns
# print(colors.head())

# --- Step 4: Define a function to find the closest color ---
def get_color_name(R, G, B):
    minimum = 1e9
    cname = ""
    for i in range(len(colors)):
        try:
            r_val = int(colors.loc[i, "red"]) if "red" in colors.columns else int(colors.loc[i, "R"])
            g_val = int(colors.loc[i, "green"]) if "green" in colors.columns else int(colors.loc[i, "G"])
            b_val = int(colors.loc[i, "blue"]) if "blue" in colors.columns else int(colors.loc[i, "B"])
        except:
            continue

        d = abs(R - r_val) + abs(G - g_val) + abs(B - b_val)
        if d < minimum:
            minimum = d
            cname = colors.loc[i, "name"]
    return cname

# --- Step 5: Mouse click setup ---
clicked = False
r = g = b = xpos = ypos = 0

def draw_function(event, x, y, flags, param):
    global b, g, r, xpos, ypos, clicked
    if event == cv2.EVENT_LBUTTONDOWN:
        clicked = True
        xpos, ypos = x, y
        b, g, r = img[y, x]
        b, g, r = int(b), int(g), int(r)

cv2.namedWindow('Color Detection')
cv2.setMouseCallback('Color Detection', draw_function)

# --- Step 6: Display and show color name ---
while True:
    cv2.imshow("Color Detection", img)
    if clicked:
        cv2.rectangle(img, (20, 20), (750, 60), (b, g, r), -1)
        text = f"{get_color_name(r, g, b)} R={r} G={g} B={b}"

        text_color = (0, 0, 0) if (r + g + b) >= 400 else (255, 255, 255)
        cv2.putText(img, text, (50, 50), 2, 0.8, text_color, 2, cv2.LINE_AA)
        clicked = False

    if cv2.waitKey(20) & 0xFF == 27:
        break

cv2.destroyAllWindows()
