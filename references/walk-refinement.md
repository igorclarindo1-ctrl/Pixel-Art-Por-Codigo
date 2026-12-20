# Natural biped walk refinement (V18)

Use for original human/humanoid walking in any camera, whether hand-authored indexed poses, projected motion guides, or a deforming 3D rig. Adapt to style/anatomy and to the actual gameplay movement. Read motion-workflow and animation-polish first.

## Resolve mechanics before decorating

- Observe or record a permitted full stride in profile and front/rear or three-quarter view. Mark when weight transfers, sole makes contact and rolls, which leg supports, and when the other swings. For each intended style note tempo, stride length, stance width, torso lean, arm carriage, gaze and asymmetries. A walk on ice, tiptoe, carrying a heavy object or using prosthetic limbs needs different choices.
- Establish pace in world units. One full two-step cycle of duration T at constant speed v travels v*T; the two steps need not cover equal distances or take equal time. Pose in place if useful, but preview on translating ground and ensure the engine speed matches the authored cycle.
- Build both footfall extremes on the native grid (or fixed-scale rig), then purposeful weight-acceptance, passing and push/release poses. Keep contact length and support phases intentional; an ordinary walk is not a run with alternating flight intervals.
- Solve pelvis motion before shoulders: local side shift toward the supporting limb, a subtle up/down path and rotation with the stride. For a stylized character adapt the amount, don't prescribe a universal number of pixels. The chest counter-turns with the pelvis; the shoulders and arms need their own changing angles. Check sagittal and frontal balance, not only the silhouette in one camera.
- In a natural heel-first walk the heel lands, the rest of the foot can settle on the ground, the heel lifts while the forefoot/toe supports, then the foot leaves. The ankle and knee flex in concert. In a tiptoe walk select corresponding forefoot anchors instead. Model heel and toe as separate physical points, not one rigid foot center. Do not require the heel to remain fixed during toe support.
- Use joint length and rig constraints in anatomical space. The apparent length of a projected thigh/shin/arm changes with foreshortening; do not enforce a constant projected length or draw a sudden knee inversion. When a foot is planted, derive local projected contact from fixed world landmark minus actor displacement, not from a free easing curve. If speed changes, recompute motion or adjust step path/timing.
- Animate upper arm, forearm and wrist with different phase/amplitude while maintaining connected anatomy. Show arm backswing, elbow transition, wrist follow-through, not the same rigid silhouette alternating by a pixel. Head can settle slightly later than chest; preserve intended gaze and cranial volume. Add hair and fabric only once primary motion reads.
- Use chosen camera projection for native marks; distinguish depth motion from lateral displacement and actual foot clearance from projected screen y. For top-down and isometric angles, review alternate views or world-space contacts when possible. For profile emphasize stride, loading and foot roll. For a direct front/rear view emphasize support transfer, overlap and sagittal motion seen in depth; check heading instead of rotating the head toward the player.
- At small native sizes reserve pixels for changes that read: shifting hip contour, bent knee, heel/toe silhouette, changing negative space around arms. Preserve facial clusters and avoid subpixel flicker through deliberate redraw/holds. Use enough distinct poses and an appropriate cadence; a smoother editor curve or more exported drawings alone does not fix a stiff walk.

## Personality and transitions

Start with a plausible neutral walk, then vary timing and shape with intent. A stealth action can lift the advancing foot briskly but lower it deliberately, reduce height and use arms for balance. A tired walk may use shorter steps, lower gaze or a less energetic recovery; a brisk walk may maintain stronger propulsion. Avoid generic stereotypes and uncontrolled symmetrical mirroring: draft the reverse step, refine individual poses and props.

Plan start, sustained cycle, stop and turn separately. For stopping, reduce root translation as the last step lands, bring the other foot into balanced support, settle torso and arms with delay; don't freeze at an arbitrary passing pose. Respond to input promptly while keeping grounded anchors coherent. For scripted cutscenes, allow purposeful lead-in and recovery. Preview moving ground at game speed, both step transitions and loop seam. If using a motion rig, inspect curves and end-effector positions then redraw/native rasterize and refine; never equate a mathematically stable rig with polished native art.

## Optional multi-anchor foot-roll audit

Use `scripts/foot_roll_audit.py plan.json --max-slip 1` after verifying marks against real rendered pixels or projected rig landmarks. Use the old motion_audit for single persistent anchors (unchanged). Schema:
```json
{
  "canvas":[48,64], "loop_displacement":[24,0],
  "gait":"walk",
  "frames":[
    {"name":"L contact","duration_ms":85,"actor_offset":[0,0],
     "feet":{
       "L":{"heel":[31,59],"toe":[36,57],"planted":["heel"]},
       "R":{"heel":[14,56],"toe":[19,59],"planted":["toe"]}
     }},
    {"name":"L down","duration_ms":85,"actor_offset":[2,0],
     "feet":{
       "L":{"heel":[29,59],"toe":[34,59],"planted":["heel","toe"]},
       "R":{"heel":[11,53],"toe":[16,56],"planted":[]}
     }}
  ]
}
```
This is a schema fragment, NOT a complete cycle. Provide one record per frame. Coordinates are local projected integer screen pixels; actor_offset is accumulated projected displacement in those units (can be fractional). loop_displacement advances the first frame when measuring the seam. Specify `gait:"walk"` to flag sampled frames without support, or `"other"` for actions where no support can be intended. Each foot needs consistent IDs and two anatomically identified heel/toe marks across samples; planted explicitly lists which physical points are supporting weight. For toes/heels occluded in the actual view, only use credible projected rig marks or label the test as unverified.

The audit measures only an anchor planted in BOTH consecutive samples, reports which mode each foot uses, shared-anchor transitions, missing observations, a support change between frames with no shared anchor, and seam drift. Contact transfer without a common sampled anchor is an uncertainty, not necessarily an error. It does not infer true pressure, foot rolling in continuous time, balance, anatomy, depth or quality; projected contacts can hide motion along the camera axis. Confirm mesh/landmark measurements in world coordinates when necessary and visually compare against background. A diagnostic result must not be presented as a natural animation certification.

## Sources and transfer

The user-provided Don Kim workshop page and YouTube description introduce a biped walk demonstration, but the actual video/transcript was not accessible in this study; do not attribute specific instructions to an unwatched workshop. Supplemented by the official written summaries of Jason Martinsen's basic walk and Natasha Krinsky's stealth walk. Adapted the procedural diagnostic and native pixel steps independently; not their exact methodology or a reproduced demonstration. See animation-sources.md.
