# AI Video Production Blueprint Rulebook
## A practical standard for planning, generating, and assembling AI-generated videos

**Version:** 1.0  
**Purpose:** Provide a repeatable production system for AI-generated films, animations, advertisements, explainers, and short-form videos.

---

## 1. Purpose and guiding principles

An AI-generated video is not just a prompt. It is a coordinated set of creative decisions, reference assets, shot instructions, generated clips, audio, and editing choices.

Use this rulebook to plan the production before generating footage.

### Core principles

1. **Plan before generating.** Establish the concept, script, characters, locations, visual style, and shot plan first.
2. **Separate project-wide rules from shot-specific prompts.** Keep a global project bible, then write a focused prompt for each shot.
3. **Use stable IDs.** Give characters, locations, props, scenes, shots, and voices unique identifiers.
4. **Use visual references.** Reference images help maintain character, wardrobe, prop, and environment consistency.
5. **Describe motion clearly.** Video prompts should explain what changes over time, not only what the first frame looks like.
6. **Keep each shot focused.** Prefer one coherent action per generated clip rather than many unrelated actions.
7. **Plan continuity.** Track positions, props, wardrobe, lighting, weather, and action between adjacent shots.
8. **Check tool capabilities.** Not every video model supports every duration, aspect ratio, resolution, camera control, audio feature, or reference input.
9. **Review and iterate.** Treat generated clips as drafts that need quality control and editing.
10. **Respect rights and consent.** Use assets, voices, likenesses, music, and source material that you have permission to use.

---

## 2. End-to-end production workflow

Follow this order for a typical project:

1. Define the video concept and audience.
2. Choose the format, genre, purpose, and target platform.
3. Write the story outline and script.
4. Build the character bible and character reference sheets.
5. Build the location and environment bible.
6. Define important props and recurring objects.
7. Establish the visual style, color palette, and lighting approach.
8. Break the script into scenes.
9. Create a storyboard for each scene.
10. Break scenes into individual shots.
11. Write image-generation prompts for reference frames and keyframes.
12. Write video-generation prompts for each shot.
13. Plan dialogue, voice, music, ambience, and sound effects.
14. Generate and review images and clips.
15. Assemble, edit, mix, and grade the video.
16. Run continuity and quality checks.
17. Export and archive the final project and source assets.

**Workflow rule:** Do not begin full video generation until the script, core character references, location references, and shot plan are sufficiently stable.

---

## 3. Project concept and creative brief

Create a one-page brief before writing detailed prompts.

### Required fields

| Field | What to record |
|---|---|
| Project ID | Unique project identifier, e.g. `VIDEO_001` |
| Working title | Current title |
| Logline | One-sentence summary of the story |
| Concept | The central idea |
| Purpose | Entertainment, education, advertising, documentary, etc. |
| Genre | Drama, comedy, sci-fi, fantasy, thriller, etc. |
| Target audience | Intended viewers |
| Platform | YouTube, Shorts, Reels, website, presentation, etc. |
| Target duration | Approximate finished runtime |
| Language | Spoken and on-screen language |
| Tone and mood | Hopeful, tense, playful, emotional, etc. |
| Story format | Live-action look, 2D animation, 3D animation, mixed media, etc. |
| Call to action | If applicable |
| Constraints | Budget, tools, content restrictions, deadlines, etc. |

### Concept checklist

- [ ] The idea can be explained clearly in one or two sentences.
- [ ] The intended audience is identified.
- [ ] The purpose and platform are known.
- [ ] The genre and emotional tone are clear.
- [ ] The approximate duration is realistic.
- [ ] The story has a beginning, middle, and ending.

---

## 4. Script and storyline

The script describes what happens and what is said. It does not replace the storyboard or shot list.

### Plan three levels

**A. Story outline**

Summarize the complete story in a beginning, middle, and ending.

**B. Scene-level script**

Divide the story into scenes. Each scene should have a clear dramatic purpose and a location/time context.

**C. Dialogue and narration**

Write the exact spoken words, identify the speaker, and note delivery or emotional intent.

### Script fields

- Scene ID
- Scene heading or slugline
- Time and location
- Action description
- Character names/IDs
- Dialogue
- Voice-over or narration
- Important sound cues
- Story purpose or emotional beat

### Script rules

- Give each scene a reason to exist.
- Keep dialogue natural and concise.
- Avoid asking a short clip to communicate too many events.
- Distinguish spoken dialogue from narration and on-screen text.
- Do not rely on a video model to invent critical plot information.
- Check that the total scene and shot durations fit the target runtime.

---

## 5. Character bible and character references

A character bible is the authoritative description of each recurring character.

### Character profile template

| Field | Description |
|---|---|
| Character ID | Stable ID, e.g. `CHAR_001` |
| Name | Character's name |
| Story role | Protagonist, antagonist, supporting character, etc. |
| Age range | Approximate age |
| Physical appearance | Face shape, hair, eyes, build, distinguishing features |
| Clothing | Exact outfit and colors |
| Footwear | Type and color |
| Accessories | Watch, glasses, jewellery, bag, etc. |
| Posture and mannerisms | Typical stance and gestures |
| Personality | Key traits |
| Emotional range | Relevant emotions |
| Voice ID | Linked voice profile |
| Reference assets | File names or links to approved images |
| Continuity notes | Details that must not change |

### Recommended character reference assets

- Front view
- Side view
- Back view
- Three-quarter view
- Facial expression sheet
- Full-body pose sheet
- Wardrobe reference
- Important accessory close-ups

### Character consistency rules

- Keep the same character ID in every scene and prompt.
- Reuse approved reference images where the tool supports them.
- Describe distinguishing facial and body features consistently.
- Do not casually change hair, clothing, age, accessories, or proportions.
- If a wardrobe or appearance change is part of the story, record when and why it happens.
- Use the same voice profile for the same character unless the story specifies otherwise.

**Naming convention:** `CHAR_001_Alex_Front.png`, `CHAR_001_Alex_Expressions.png`.

---

## 6. Location and environment bible

Create a profile for every recurring location.

### Location profile template

| Field | Description |
|---|---|
| Location ID | Stable ID, e.g. `LOC_001` |
| Name | Location name |
| Type | Interior, exterior, landscape, room, street, etc. |
| Architecture/geography | Layout and structural features |
| Time of day | Dawn, noon, evening, night, etc. |
| Weather | Clear, rainy, foggy, snowy, etc. |
| Lighting | Source, direction, softness, and color |
| Color palette | Dominant and accent colors |
| Atmosphere | Calm, crowded, eerie, lively, etc. |
| Background details | Buildings, furniture, landscape, signage |
| Reference assets | Approved environment images |
| Continuity notes | Details that must remain stable |

### Recommended environment references

- Establishing wide view
- Main camera angle
- Reverse angle, if needed
- Important corners or areas
- Day/night or weather variants, if the story requires them

### Environment continuity rules

- Keep architecture and layout consistent.
- Track doors, windows, furniture, and important background objects.
- Keep time of day and weather consistent unless the story changes them.
- Reuse location references for recurring settings.
- Record intentional environmental changes, such as damage, fire, or a door opening.

---

## 7. Props and recurring objects

A prop is an object that matters visually or is handled by a character.

### Prop register

| Field | Description |
|---|---|
| Prop ID | Stable ID, e.g. `PROP_001` |
| Name | Object name |
| Appearance | Shape, material, color, size |
| Distinguishing details | Marks, labels, lights, damage |
| Owner/holder | Character or location |
| First appearance | Scene/shot ID |
| Later appearances | Scene/shot IDs |
| State changes | Open/closed, on/off, damaged/intact |
| Reference asset | Approved image |

### Prop continuity rules

- Track which character holds or carries each important object.
- Record where the object is placed at the end of a shot.
- Keep design, scale, color, and condition consistent.
- Record state changes explicitly.
- Avoid introducing a critical prop without establishing it in the story.

---

## 8. Visual style and art direction

Define the visual language for the entire project.

### Art direction fields

- Medium: photorealistic, 2D animation, 3D animation, stop-motion look, illustration, etc.
- Genre influences: broad descriptive references, not just a list of unrelated styles.
- Level of realism: stylized, semi-realistic, realistic.
- Texture: smooth, painterly, grainy, metallic, etc.
- Detail level: minimal, moderate, highly detailed.
- Color palette: dominant, secondary, and accent colors.
- Contrast: low, medium, high.
- Composition: symmetrical, balanced, dynamic, minimal, etc.
- Lens/visual character: natural, wide, compressed, distorted, etc.
- Consistency rules: styles or elements that must not change.

### Art direction rule

Write a short global style paragraph and reuse it across shot prompts. Add shot-specific variations only when required by the story.

---

## 9. Scene breakdown

A scene is a continuous story unit, usually defined by a location, time, or dramatic situation. A scene can contain multiple shots.

### Scene register

| Field | Description |
|---|---|
| Scene ID | `SC_001` |
| Scene title | Short descriptive title |
| Story purpose | Why the scene exists |
| Location ID | Where it happens |
| Time/weather | When and under what conditions |
| Characters | Character IDs present |
| Props | Important prop IDs |
| Summary | What happens |
| Dialogue | Relevant lines |
| Emotional beat | Intended audience feeling |
| Start condition | What is true at the beginning |
| End condition | What is true at the end |
| Estimated duration | Planned scene length |
| Continuity notes | Links to prior/following scenes |

### Scene rules

- Give each scene a clear purpose.
- Record who is present and where they are.
- Define the starting and ending story states.
- Separate scene planning from shot planning.
- Use scene IDs consistently in storyboards, prompts, and edit timelines.

---

## 10. Storyboard and keyframes

A storyboard is a visual plan of the story. It helps catch staging and continuity problems before video generation.

### Storyboard panel fields

- Scene ID and shot ID
- Panel number
- Reference image or sketch
- Character positions
- Important props
- Camera framing
- Main action
- Direction of movement
- Approximate duration
- Notes for the next panel

### Keyframe planning

For each important shot, consider:

- **Start frame:** The initial composition and character state.
- **Action/development:** What changes during the shot.
- **End frame:** The final composition and state.

Not every shot requires separate start and end images. Use them when they help control composition, action, or continuity and when the chosen model supports them.

### Storyboard rules

- Make the action readable in each panel.
- Show screen direction and character positions.
- Keep character and prop designs consistent with approved references.
- Use a new panel when the camera angle or meaningful action changes.
- Do not mistake a storyboard image for a finished video frame.

---

## 11. Shot list and camera language

A shot is a single camera setup or continuous visual take. A scene usually contains one or more shots.

### Common shot sizes

| Shot type | Typical use |
|---|---|
| Extreme wide shot | Establish a large environment |
| Wide shot | Show subject and surroundings |
| Full shot | Show the full character |
| Medium shot | Show the character around waist-up |
| Close-up | Emphasize face or important object |
| Extreme close-up | Show a very small detail |
| Over-the-shoulder | Conversation or viewpoint |
| Point-of-view (POV) | Show what a character sees |
| Two-shot | Show two characters together |
| Insert shot | Emphasize an object or detail |

### Common camera angles

- Eye-level
- Low angle
- High angle
- Overhead/top-down
- Dutch angle
- Ground-level
- Bird's-eye view

### Common camera movements

- Static/locked-off
- Pan
- Tilt
- Dolly in/out
- Tracking/follow
- Crane or jib movement
- Push-in/pull-out
- Orbit
- Handheld
- Zoom, when appropriate

### Shot list template

| Field | Description |
|---|---|
| Shot ID | `SC_001_SH_001` |
| Scene ID | Parent scene |
| Shot purpose | What the audience should understand or feel |
| Framing | Wide, medium, close-up, etc. |
| Angle | Eye-level, low, high, etc. |
| Camera movement | Static, pan, track, dolly, etc. |
| Subject | Character or object |
| Action | One clear main action |
| Composition | Subject placement and background |
| Start state | Initial position/action |
| End state | Final position/action |
| Duration | Planned clip length |
| Dialogue/audio | Spoken line and sound cues |
| Reference assets | Images to provide to the model |
| Continuity | What must match adjacent shots |

### Camera rules

- Choose a shot size that supports the story beat.
- Specify camera movement only when it contributes to the shot.
- Avoid conflicting instructions, such as “static camera” and “rapid tracking movement.”
- Describe the subject's movement separately from camera movement.
- Keep screen direction consistent across connected shots unless a deliberate change is intended.

---

## 12. Character action, movement, and expression

Video prompts need clear descriptions of movement over time.

### Action description checklist

Specify:

1. Starting posture and position.
2. Main physical action.
3. Direction and speed of movement.
4. Hand and body gestures.
5. Interaction with objects or other characters.
6. Facial expression and gaze.
7. Ending posture or position.

### Weak vs. stronger direction

**Weak:** “The engineer is scared.”

**More actionable:** “The engineer takes two small steps backward, widens his eyes, raises his eyebrows, and turns his head toward the sound. He pauses, holding his breath.”

### Movement categories

- Locomotion: walking, running, turning, climbing.
- Gestures: pointing, waving, reaching, shrugging.
- Object interaction: lifting, opening, pressing, holding.
- Facial movement: blinking, smiling, frowning, looking away.
- Interaction: approaching, avoiding, embracing, handing over an object.

### Movement rules

- Use physically plausible actions.
- Keep the number of major actions manageable per clip.
- Specify what moves and what remains still.
- Describe the beginning and ending state.
- Avoid vague instructions such as “moves naturally” when a specific action matters.

---

## 13. Dialogue, voice, and lip-sync

### Voice profile template

| Field | Description |
|---|---|
| Voice ID | `VOICE_001` |
| Character ID | Linked character |
| Voice type | Descriptive voice category |
| Pitch | Low, medium, high |
| Tone | Warm, calm, bright, stern, etc. |
| Accent/language | Required language and accent |
| Pace | Slow, moderate, fast |
| Texture | Smooth, breathy, raspy, etc. |
| Emotional range | Relevant delivery styles |
| Reference | Approved voice sample, if available |
| Consistency notes | What should remain stable |

### Dialogue cue template

- Scene/shot ID
- Speaker/character ID
- Exact dialogue
- Language
- Delivery/emotion
- Pace and pauses
- Start/end timing, if known
- Lip-sync requirement
- Whether the line is on-camera or voice-over

### Voice rules

- Keep a character's voice consistent across scenes.
- Distinguish dialogue from narration and off-screen speech.
- Do not paraphrase lines that must be exact.
- Check pronunciation of names and technical terms.
- Use authorized voice likenesses and voice samples.
- Review lip-sync separately; not every generator produces reliable speech animation.

---

## 14. Audio and sound design

Plan audio in layers.

### Audio categories

**Dialogue:** Words spoken by characters.

**Narration/voice-over:** Spoken information not necessarily tied to a visible speaker.

**Background music (BGM):** Music supporting the mood and pacing.

**Sound effects (SFX):** Specific sounds such as footsteps, impacts, doors, alarms, or machine sounds.

**Ambience:** Continuous environmental sound such as wind, rain, traffic, room tone, or crowd noise.

### Audio cue sheet

| Time or shot | Audio type | Cue | Level/priority | Notes |
|---|---|---|---|---|
| Opening | Music | Suspenseful ambient music | Medium | Establish mood |
| Walking shot | SFX | Footsteps | Clear | Match visible steps |
| Exterior | Ambience | Wind and distant city noise | Low | Continuous bed |
| Discovery | SFX | Machine hum | Medium | Build gradually |
| Dialogue | Dialogue | Character line | Foreground | Keep intelligible |

### Sound rules

- Dialogue must remain understandable.
- Music should support rather than overpower speech.
- Match sound effects to visible actions.
- Use ambience to make environments feel coherent.
- Plan fades and transitions between audio cues.
- Check licensing and usage rights for music and sound assets.

---

## 15. Lighting and color palette

### Lighting attributes

- Source: sun, moon, lamp, screen, practical light, etc.
- Direction: front, side, back, top, underlight.
- Quality: soft or hard.
- Intensity: low, medium, high.
- Color temperature: warm, neutral, cool.
- Contrast: low-key, high-key, balanced.
- Atmosphere: haze, fog, dust, rain, etc.

### Color palette plan

Record:
- Dominant colors
- Secondary colors
- Accent colors
- Shadow color
- Highlight color
- Colors reserved for important story elements

### Lighting and color rules

- Keep lighting direction plausible within a continuous space.
- Maintain a consistent palette across connected shots.
- Change lighting when the story or location changes.
- Avoid contradictory instructions, such as bright midday sunlight and deep nighttime lighting in the same unchanged moment.

---

## 16. Scene continuity and transitions

Continuity means that details remain logically consistent from shot to shot.

### Continuity checklist

**Character**
- Face and physical appearance
- Hair and wardrobe
- Accessories
- Body position and screen direction
- Emotional state

**Props**
- Which character holds each object
- Object position
- Object state: open/closed, on/off, damaged/intact
- Object orientation and appearance

**Environment**
- Location layout
- Door/window positions
- Furniture and background objects
- Weather and time of day
- Lighting direction and color

**Action**
- Movement direction
- Action completion
- Character and object positions at cut points
- Cause and effect between shots

### Transition types

- Hard cut
- Fade in/out
- Dissolve/crossfade
- Match cut
- Whip pan
- Wipe
- Audio bridge/J-cut/L-cut

### Continuity rules

- Record the end state of every important shot.
- Use that end state as the starting reference for the next connected shot.
- Make intentional changes explicit.
- Do not rely on a video model to remember details from an earlier generation; provide the necessary references and instructions again.
- Review adjacent clips together, not only as isolated outputs.

---

## 17. Timing and pacing

### Timing plan

Record duration at both scene and shot level.

| Shot ID | Planned duration | Dialogue | Action timing | Notes |
|---|---:|---|---|---|
| SC_001_SH_001 | 5 sec | None | Slow reveal | Establish location |
| SC_001_SH_002 | 4 sec | Short line | Character enters | Medium shot |
| SC_001_SH_003 | 6 sec | None | Walk and pause | Tracking shot |

### Pacing considerations

- Give important reactions enough screen time.
- Allow dialogue room for natural pauses.
- Use shorter shots for urgency when appropriate.
- Use longer shots for atmosphere or emotional moments.
- Match music changes to story beats.
- Account for the actual clip lengths supported by the chosen model.

The sum of shot durations should approximately match the planned runtime, allowing for editing, titles, transitions, and credits.

---

## 18. Technical delivery specifications

Decide the intended output before generation.

| Specification | Common options |
|---|---|
| Aspect ratio | 16:9, 9:16, 1:1, other supported ratios |
| Orientation | Landscape, portrait, square |
| Resolution | 720p, 1080p, 4K, depending on tool |
| Frame rate | 24, 25, 30, 50, 60 fps, depending on tool |
| Container | MP4, MOV, other supported formats |
| Codec | Based on editing and delivery needs |
| Audio | Sample rate/channel layout supported by workflow |
| Captions | Embedded or separate subtitle file |
| Platform | YouTube, social media, website, presentation, etc. |

### Technical rules

- Check the model's actual supported settings.
- Use the target platform's current delivery requirements.
- Generate in a consistent aspect ratio where possible.
- Avoid mixing frame rates without a reason.
- Keep source files and final exports separate.
- Retain high-quality masters when practical.

---

## 19. Master project bible

The project bible is the central source of truth for the production.

### Recommended project-level fields

```text
PROJECT ID:
[VIDEO_001]

TITLE:
[Project title]

LOGLINE:
[One-sentence story summary]

GENRE:
[Genre]

PURPOSE:
[Purpose]

TARGET AUDIENCE:
[Audience]

PLATFORM:
[YouTube / Reels / Shorts / etc.]

TARGET DURATION:
[Runtime]

LANGUAGE:
[Language]

VISUAL STYLE:
[Global visual style]

COLOR PALETTE:
[Dominant and accent colors]

ASPECT RATIO:
[16:9 / 9:16 / etc.]

RESOLUTION:
[Target resolution]

FRAME RATE:
[Target frame rate]

CHARACTERS:
[Character IDs]

LOCATIONS:
[Location IDs]

PROPS:
[Prop IDs]

VOICE PROFILES:
[Voice IDs]

AUDIO DIRECTION:
[Music, ambience, and sound approach]

CONTINUITY RULES:
[Project-wide consistency requirements]

TOOL CONSTRAINTS:
[Model-specific limits and supported features]
```

---

## 20. Reusable shot-level video prompt template

Use this template for each generated shot. Remove fields that are irrelevant or unsupported by the selected tool.

```text
PROJECT:
[Project name and project ID]

SCENE ID:
[Scene identifier]

SHOT ID:
[Shot identifier]

SHOT PURPOSE:
[What this shot communicates]

CHARACTER:
[Character ID and approved reference]

CHARACTER APPEARANCE:
[Only essential identifying details and wardrobe]

LOCATION:
[Location ID and environment reference]

ACTION:
[One clear, specific action described over time]

BODY MOVEMENT:
[Posture, gestures, direction, speed]

FACIAL EXPRESSION:
[Emotion, gaze, and facial movement]

PROPS:
[Relevant prop IDs and their state]

CAMERA FRAMING:
[Wide / medium / close-up / etc.]

CAMERA ANGLE:
[Eye-level / low / high / etc.]

CAMERA MOVEMENT:
[Static / pan / dolly / tracking / etc.]

COMPOSITION:
[Subject position, foreground, background]

VISUAL STYLE:
[Global style and any shot-specific detail]

LIGHTING:
[Source, direction, softness, intensity, color]

COLOR:
[Palette and grading direction]

ENVIRONMENT MOVEMENT:
[Rain, wind, fog, moving background elements, etc.]

DIALOGUE:
[Exact spoken words, or NONE]

VOICE DIRECTION:
[Voice ID, delivery, emotion, pace]

AUDIO:
[Music, sound effects, ambience, or NONE]

STARTING STATE:
[Initial subject and camera state]

ENDING STATE:
[Final subject and camera state]

CONTINUITY:
[Details that must match previous and next shots]

DURATION:
[Requested duration]

OUTPUT:
[Aspect ratio, resolution, frame rate, if supported]

AVOID:
[Specific unwanted visual or motion outcomes]
```

### Prompt-writing rules

- Put the most important subject and action early in the prompt.
- Use concrete visual language.
- Describe one main action clearly.
- State camera behavior separately from subject behavior.
- Avoid contradictory instructions.
- Avoid long lists of unrelated visual adjectives.
- Include references where supported.
- Use negative instructions sparingly and specifically.
- Do not assume the model understands project IDs; pair IDs with reference images or descriptive text.
- Keep tool-specific settings in the controls provided by the tool when possible.

---

## 21. Image-generation prompt template

Use this to create character references, location references, props, storyboard panels, and keyframes.

```text
ASSET TYPE:
[Character / location / prop / storyboard / keyframe]

ASSET ID:
[Unique ID]

SUBJECT:
[What must appear]

REFERENCE:
[Approved reference images, if available]

APPEARANCE:
[Specific visual details]

POSE OR COMPOSITION:
[Pose, placement, framing, perspective]

ENVIRONMENT:
[Background and setting]

LIGHTING:
[Light source, direction, quality, color]

COLOR PALETTE:
[Dominant and accent colors]

VISUAL STYLE:
[Project-wide style]

CAMERA:
[View, angle, lens impression, framing]

CONTINUITY:
[Features that must match existing assets]

OUTPUT:
[Aspect ratio, orientation, resolution if supported]

AVOID:
[Unwanted changes or artifacts]
```

### Image asset rules

- Generate character references before complex scenes.
- Approve a canonical design for recurring characters.
- Keep reference sheets clean and readable.
- Generate environment references before shots that depend on them.
- Label and organize all approved images.
- Do not use a newly generated inconsistent image as a reference without reviewing it.

---

## 22. Editing and post-production

AI generation is only one part of production. Assemble the best clips into a coherent final video.

### Editing checklist

- [ ] Select the best generated take for each shot.
- [ ] Trim unwanted frames and awkward starts/ends.
- [ ] Arrange shots in story order.
- [ ] Check screen direction and continuity.
- [ ] Add transitions only where useful.
- [ ] Synchronize dialogue and lip movements where possible.
- [ ] Add music, ambience, and sound effects.
- [ ] Balance audio levels.
- [ ] Add subtitles and titles if required.
- [ ] Apply consistent color correction and grading.
- [ ] Check pacing and total runtime.
- [ ] Export and watch the complete video from beginning to end.

### Suggested editing tools

- DaVinci Resolve — editing, color grading, and audio post-production.
- Adobe Premiere Pro — editing and finishing.
- Other editors may be used if they meet the project's requirements.

---

## 23. Quality control and approval gates

Review the project at several stages rather than waiting until the final export.

### Gate 1: Script approval

- [ ] Story is understandable.
- [ ] Beginning, middle, and ending work.
- [ ] Dialogue is correct.
- [ ] Runtime is realistic.

### Gate 2: Asset approval

- [ ] Character designs are approved.
- [ ] Location references are approved.
- [ ] Important props are approved.
- [ ] Visual style is consistent.

### Gate 3: Shot approval

- [ ] Shot communicates its purpose.
- [ ] Action is understandable.
- [ ] Camera movement is appropriate.
- [ ] No major visual artifacts.
- [ ] Character and prop continuity is acceptable.

### Gate 4: Audio approval

- [ ] Dialogue is intelligible.
- [ ] Voice identity is consistent.
- [ ] Lip-sync is acceptable where required.
- [ ] Music and effects are balanced.
- [ ] No unwanted clipping or silence.

### Gate 5: Final video approval

- [ ] Story flows correctly.
- [ ] No missing or duplicated shots.
- [ ] Transitions are clean.
- [ ] Color and audio are consistent.
- [ ] Captions and titles are accurate.
- [ ] Export specifications are correct.
- [ ] Rights and permissions have been checked.

---

## 24. File organization and naming convention

Use a consistent folder structure for every project.

```text
VIDEO_001_The_Lost_City/
|
|-- 01_Project_Bible/
|   |-- project_brief.md
|   |-- continuity_log.md
|
|-- 02_Script/
|   |-- master_script.md
|   |-- dialogue_script.md
|
|-- 03_Characters/
|   |-- CHAR_001_Alex/
|   |   |-- character_profile.md
|   |   |-- references/
|
|-- 04_Locations/
|   |-- LOC_001_Abandoned_City/
|   |   |-- location_profile.md
|   |   |-- references/
|
|-- 05_Props/
|   |-- prop_register.md
|   |-- references/
|
|-- 06_Storyboard/
|   |-- SC_001/
|
|-- 07_Shot_List/
|   |-- shot_list.md
|
|-- 08_Prompts/
|   |-- image_prompts/
|   |-- video_prompts/
|
|-- 09_Generated_Assets/
|   |-- images/
|   |-- video_clips/
|   |-- audio/
|
|-- 10_Edit_Project/
|
|-- 11_Exports/
|
|-- 12_Archive/
```

### Naming convention

Use stable IDs and version numbers.

Examples:

- `VIDEO_001_Project_Bible_v01.md`
- `CHAR_001_Alex_Front_v03.png`
- `LOC_001_City_Establishing_v02.png`
- `SC_001_SH_003_VideoPrompt_v01.md`
- `SC_001_SH_003_Take_02.mp4`
- `VOICE_001_Alex_Line_004.wav`

Never overwrite an approved asset without retaining a version or backup.

---

## 25. Tool selection by production stage

Tool capabilities and pricing change. Verify current features, access, generation limits, licensing, and export options before choosing a tool.

| Production stage | Example tools | Typical use |
|---|---|---|
| Planning and writing | ChatGPT, Claude | Concept, script, bibles, shot lists, prompts |
| Image and concept art | Midjourney and other image generators | Characters, locations, props, storyboards |
| Video generation | Runway, Google Veo and other video models | Text-to-video and image-to-video |
| Voice generation | ElevenLabs and other voice tools | Dialogue and narration |
| Editing and finishing | DaVinci Resolve, Premiere Pro | Assembly, audio, color, export |

Choose tools based on the required output, reference-image support, character consistency, motion quality, audio features, editing needs, and usage rights.

---

## 26. Common mistakes to avoid

1. Writing one large prompt for an entire multi-minute film.
2. Starting video generation before approving the main character design.
3. Changing character descriptions between shots.
4. Forgetting to track props and wardrobe.
5. Describing only the scene appearance but not the action.
6. Mixing camera movement with character movement ambiguously.
7. Giving one short clip too many actions.
8. Ignoring the start and end states of connected shots.
9. Using inconsistent aspect ratios or visual styles.
10. Adding dialogue without planning voice and lip-sync.
11. Relying on generated audio without checking it.
12. Assuming every video model supports the same prompt controls.
13. Skipping review and continuity checks.
14. Failing to save prompts, references, and approved takes.
15. Using copyrighted material or real people's likenesses or voices without appropriate permission.

---

## 27. Quick-start checklist

Use this condensed checklist when beginning a new project.

### Planning
- [ ] Concept and logline
- [ ] Purpose and target audience
- [ ] Genre, tone, and duration
- [ ] Platform and output specifications

### Story
- [ ] Story outline
- [ ] Master script
- [ ] Scene breakdown
- [ ] Dialogue and narration

### Assets
- [ ] Character bible and references
- [ ] Location bible and references
- [ ] Prop register and references
- [ ] Visual style and color palette

### Visual planning
- [ ] Storyboard
- [ ] Keyframes where useful
- [ ] Shot list
- [ ] Camera and movement directions

### Generation
- [ ] Image prompts
- [ ] Video prompts
- [ ] Voice profiles
- [ ] Audio cue sheet
- [ ] Continuity instructions

### Finishing
- [ ] Generated clips reviewed
- [ ] Editing and transitions
- [ ] Dialogue, music, and sound effects
- [ ] Color grading
- [ ] Quality control
- [ ] Final export and archive

---

## 28. Final production rule

**Plan the film first. Approve the visual assets second. Generate and review individual shots third. Assemble and finish the film last.**

The most reliable AI video workflow is a repeatable production system:

**Concept → Script → Character/Location/Prop Bibles → Storyboard → Shot List → Image References → Video Generation → Audio → Editing → Quality Control → Export.**

Keep the project bible as the source of truth, use stable IDs for every recurring asset, and give each video shot a focused prompt with clear action, camera direction, and continuity requirements.
