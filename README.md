# Galvanization Process Monitoring (Computer Vision)

Production computer-vision system monitoring a galvanization line where steel beams pass through chemical dipping, drying and zinc dipping tanks. Each beam must spend a controlled time in each tank; over-dipping (e.g. 7-8s where 5s is standard) harms coating quality, wastes expensive zinc and delays production.

## What it does

YOLOv3 detection on camera feeds tracks beam arrival, dip-in, dipping duration, dip-out and movement between tanks. A per-tank state machine (arrival -> dip-in -> dipping timer -> dip-out -> departure) measures dwell time and alerts operators when the standard threshold is exceeded.

## Why YOLOv3

Beams and tank zones are large and visually distinct, so YOLOv3 accuracy was sufficient for reliable event timing; speed mattered more for near-real-time alerts across camera views on available hardware. A newer model would have added latency/compute cost for accuracy we did not need.

## Note

Client production code, video and data are confidential and not included; this repo documents the system design and my work on it. Stack: Python, YOLOv3, OpenCV.

## Beam ID recognition (PaddleOCR) — my work

Each arriving beam/job carries a painted ID number (1-45 on the line). I built the ID recognition with PaddleOCR. Rather than training the model on whole numbers 1-45 — which needs far more training data and would break if the plant adds more beams — I trained digit recognition for 0-9 only. At detection time each digit is separated by its bounding box (for beam 12, '1' and '2' are boxed separately), PaddleOCR reads each digit, and the digits are combined left-to-right into the beam ID. This way any future beam number beyond 45 is recognised with no retraining. This module was designed and built by me.

## Lighting robustness — adaptive thresholding

The line has 17 tanks and lighting varied strongly by time and position: harsh sunlight exposure near some tanks in daytime, some tanks too dark at night, others with strong light reflection. Under those conditions beam numbers and jobs could not be detected reliably. We tried several image-processing techniques; adaptive thresholding was the one that worked, normalising each frame locally so detection stayed reliable across day, night and reflection conditions.

## Camera setup

9 cameras covered the 17 tanks, with a maximum of 2 tanks per camera. The main zinc tank had a dedicated single camera, since zinc dipping time is the most quality- and cost-critical step.


## Operator alert

When a beam's dwell time in a tank exceeded the standard, a buzzer alerted the operators on the line immediately, so they could act before coating quality or zinc cost was affected.


## Zinc temperature integration and abnormality alerts

The zinc tank temperature threshold and ideal dipping time were defined by the manufacturing team. Vendors periodically uploaded the actual zinc tank temperature to the client server; our system fetched it through an API from that server. If the temperature rose or fell abnormally, the ideal dipping time changed accordingly, and any abnormality triggered alerts to the team by buzzer on the line and by email.

## Team and outcome

Built by a team of six, including one intern; the PaddleOCR beam-ID module was designed and built by me. The system reduced downtime, improved working efficiency and production, and reduced unwanted zinc wastage from over-dipping. Results were reported to the manufacturing company.
