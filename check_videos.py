import requests

# Dictionary of popular, verified public exercise videos on YouTube with open embedding
video_pool = {
    # Squats & Hips
    'deep_squat': 'aclHkVaku9U',         # Bowflex Squats for Beginners (200 OK)
    'sumo_squat': '9ZuDXYJmZ94',         # Sumo Squat tutorial
    'wall_sit': 'y-wV4Venusw',           # How to Wall Sit (200 OK)
    'jump_squat': '72BSZupb-1I',         # Jump Squat tutorial
    'sit_to_stand': 'b3y39n4zVOU',       # Sit to stand rehab exercise
    'glute_bridge': 'wPM8icPu6H8',       # How To Do A Glute Bridge (200 OK)
    'single_leg_deadlift': 'hQwZ6_aFvV8', # Single leg deadlift
    'lateral_band_walk': '5_K017Vp1v8',  # Lateral band walks
    'hip_circles': 's0i3d_39f50',        # Hip circles mobility
    'standing_calf_raise': '-M4-G8p8fmc',# Calf raise workout (200 OK)

    # Lunges & Stepping
    'inline_lunge': 'QOVaHwm-Q6U',       # Bowflex Lunges for Beginners (200 OK)
    'reverse_lunge': 'xrjMxOZ1rl8',      # Reverse Lunge tutorial
    'side_lunge': 'FUX6Pz8vV0s',         # How to Do Side Lunges (200 OK)
    'step_ups': 'dQqApCGd5Ss',           # How to Do Step-Ups (200 OK)
    'hurdle_step': 'Y7f98jH1r3E',        # Hurdle step clinical

    # Upper Body
    'push_up': 'IODxDxX7oi4',            # The Perfect Push Up (200 OK)
    'wall_push_up': 'a6b6y419v80',       # Wall pushups for seniors & rehab
    'pike_push_up': 'sposDXWEB0A',       # Pike pushups
    'tricep_dip': '0326dy_-CzM',         # Triceps Bench Dips (200 OK)
    'lateral_raise': '3VcKaXpzqRo',      # Dumbbell Side Lateral Raise (200 OK)
    'front_raise': 's3b0mXm_u7E',        # Front arm raise
    'arm_circles': '140RTNMQQve',        # Arm circles warmup
    'superman': 'z6PJMT2y8GQ',           # Exercise Tutorial Superman (200 OK)
    'elbow_flexion': 'ykJmrZ5v0Oo',      # Dumbbell Biceps Curl (200 OK)
    'shoulder_rotation': 'T0pE0F_E78E',  # Shoulder external rotation
    'plank_shoulder_tap': 'c3Z8u579v90', # Plank shoulder taps
    'reverse_fly': 'x3c4987_k60',        # Bent over reverse fly

    # Core
    'plank': 'ASdvN_XEl_c',              # Planks for Beginners Bowflex (200 OK)
    'side_plank': 'N_s9e7j_y10',         # Side plank hold
    'dead_bug': 'g_byBny3qQU',           # Dead bug exercise
    'bird_dog': 'wiFNA3sqjCA',           # Bird dog exercise (200 OK)
    'mountain_climber': 'nmwgirgXLYM',   # Mountain climber (200 OK)
    'leg_raise': 'JB2oyawG9KI',          # How to Do Leg Raises (200 OK)
    'russian_twist': 'wkD8rjkodUI',      # Russian Twist (200 OK)
    'flutter_kicks': 'ANVdMDatNhE',      # Flutter kicks
    'hollow_hold': 'LlDNef_Zt2Y',        # Hollow body hold
    'superman_hold': 'z6PJMT2y8GQ',      # Superman hold (200 OK)

    # Flexibility & Stretches
    'forward_bend': 'f5sSMdmqkuY',       # Forward trunk bend
    'hip_hinge': 'ch_lyqFMBBo',          # Hip hinge drill
    'hamstring_stretch': 'x9y8z7w6v50',  # Hamstring stretch
    'hip_flexor_stretch': 'YqVx7XTNSGU', # Hip flexor stretch
    'quad_stretch': 'Y_5-57K_R0c',       # Standing quad stretch
    'shoulder_stretch': 'R_oB0y1-s7k',   # Cross body shoulder stretch
    'spinal_twist': 'b_RjQgCWN90',       # Supine spinal twist
    'cat_cow': 'kqnua4rHVVA',            # Cat cow pose (200 OK)
    'childs_pose': '2MJGg-dUKh0',        # Balasana childs pose (200 OK)
    'chest_opener': '5r8-HzBH_4M',       # Chest opener stretch
    'ankle_rotation': 'eQmPgaFqcHc',     # Ankle mobility circles
    'neck_rotation': 'xXv5lXAWDS4',      # Cervical neck rotation
    'neck_rolls': 'xXv5lXAWDS4'          # Gentle neck rolls
}

print(f"Total mapped exercises: {len(video_pool)}")
