# The Last Light - Two-Stage Workflow

## 1. Image Creation

Use [01_Image_Creation](./01_Image_Creation) to generate and approve reference assets.

- Character properties are written in one character Markdown file.
- Location properties are written in one location Markdown file.
- Prop properties are written in one prop Markdown file.
- Generate, copy, and approve each image before moving to video.

## 2. Video Creation

Use [02_Video_Creation](./02_Video_Creation) only after the image references exist.

For the complete video:
1. Copy the approved character, location, and prop images into `02_Video_Creation/References/`.
2. Open [02_Video_Creation/Scene/Scene.md](./02_Video_Creation/Scene/Scene.md).
3. Use the combined scene script, continuity notes, reference list, and shot prompts.
4. Generate each shot as a separate clip.

