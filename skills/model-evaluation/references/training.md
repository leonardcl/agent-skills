# Training and data preparation

Read before building a dataset for, training, fine-tuning or retraining a detector or classifier. Evaluating the result is the [evaluation steps](../SKILL.md); this file ends where they start. The examples come from camera-based detection and inspection work; the rules carry to other inputs.

## Before any data

1. Write what the model decides, on which camera, at what object size, and the pass bar (evaluation step 1). Name the costlier error: in safety or inspection work a false OK or false compliance is worse than a false alarm, so doubt must end in a reject or review state, never OK. Done when the decision, the bar and the costlier error are written down.
2. Try an off-the-shelf checkpoint or a non-learned rule on images from the target camera first, and train only for the gap it leaves. Color thresholds or a nearest-neighbour rule can sort colored objects almost as well as a model; a fit against a reference image can name objects that a many-class detector confuses. Done when the simple method's score on target images is recorded.
3. Measure the object in pixels at the deployment camera before promising a result. Reading small print needs roughly 300 to 600 px across the label; at about 100 px a detector can find the label while OCR reads nothing. Done when the median and smallest object sizes are recorded.
4. For a retrain, write the adoption bar before labelling or training: the gain over the current model (for example, at least 3 points with a 95% interval that excludes zero), no loss on the old test truth, a ceiling on false boxes per image, and no false OK anywhere in the program. Below the bar the model is not adopted, however close. Done when the bar is written and dated.

## Data and split

- Train on images from the deployment cameras. A recipe validated only on phone photos and video can miss around half the objects on the real cameras, while native camera tiles with the same model size find nearly all of them.
- Split by the factor that leaks: capture session, day, camera view, site, clip or risk factor, never by random frame or crop. Hash every source file and confirm no hash sits in two splits; crops of one photo and frames of one clip share a split.
- Hold out a whole capture session from training, tuning, thresholds and rule-setting. Once results on a set have shaped any choice it is spent: record it as spent and plan a new session for the final number.
- Collect what the station will meet: the final locked camera positions, the object driven or carried out and back about ten times, and staged real defects. All-good photos cannot measure defect accuracy, and defects painted onto copies of good photos prove the chain, not accuracy.
- Record site sessions as raw video or stills that replay through the deployed pipeline, and keep the plain frames of hard cases it saves as the next round's candidates. Rank the candidates with the weak-image list (evaluation step 8), not by eye: it tends to put the smallest objects of the weakest class first.
- Check per-class example counts in the deployment view before training. A class with no examples from the deployment camera may never be found, even at a very low confidence threshold, and an object type the model never saw is found well under half the time.
- Count the images the trainer actually loaded, from its log, not from the dataset file. A dataset file can list thousands of images that are broken links and never trained the model.

## Pixels and labels

- Keep native pixels: train and infer on tiles cut at the camera's own resolution, never a 4K frame shrunk to the input size. Overlapping tiles need duplicate suppression, kept coordinate offsets, and a second look centred on each box for objects larger than the overlap.
- Do not expect a larger input size to fix an unseen view: raising the input size of a model does not teach it camera views it never trained on.
- Use one class where one will do and let a reference fit name the object. A many-class detector learns where each object usually sits, so swapped objects keep their old names; training on good photos only teaches position too. Add synthetic swaps, replacements and removals.
- Label every object in each training tile and test image, or mask it as an ignore region. In training an unlabelled object teaches "background", and finishing labels can lift recall by several points. In the test truth it scores real finds as false boxes, which can inflate false boxes per photo tenfold. A photo with no approved region is not a negative.
- Add reviewed background examples. Positive crops alone produce false boxes on background structure such as lines and edges, and tight or pasted crops do not replace full scenes.
- Treat labels and class names an agent made as unconfirmed until a person checks a sample: names and visibility read from photos are wrong often enough to matter.
- Normalise polygon corner order before comparing or flattening boxes. Oriented-box outputs often run anti-clockwise while hand labels mostly run clockwise, and the mix mirrors crops and produces false findings.
- Use only augmentations the deployment can produce (no flips for printed labels). Measure an augmentation under both the conditions it targets and the plain conditions: varied-light copies can gain under warm light and blur yet lose on images as shot.

## Preprocessing and capture

- Run the same preprocessing at the same resolution in training, evaluation and deployment, taken from the config the deployed machine loads, not the code defaults. Automatic white balance (gray-world) over a strongly colored floor can shift a garment's color into another class; turning it off can fix what tuning color bands cannot.
- Record the frame size the deployed camera really gives: zones drawn on a larger preview than the camera delivers are saved at the wrong scale.
- Lock focus, exposure and white balance on cameras that collect data. A blur of 1.5 px or a warm color cast can cost a detector tens of points, and histogram normalisation (CLAHE) does not win it back.
- Take reference images from the station camera itself: a sharper reference from another camera makes every frame read as blurred.
- Check the filters around the model before blaming it: a brightness gate can delete almost every detection of a dark object.

## Record every run

- Give each run a new output directory and make dataset builders and training refuse to overwrite one. Before a batch, delete old outputs and confirm every log ends with a completion marker: a run that died (several runs at once can run the GPU out of memory) leaves its old results, and the summary mixes runs.
- Store beside the weights: the dataset version with a SHA-256 manifest of every source, the split file, the seed, the full config, the exact command, the git commit, framework versions and hardware. Train at least two seeds before claiming a gain.
- Archive the exact training set with its manifest before a model ships. A set kept on one machine, or frames deleted from a link tree, can be lost while their model stays deployed.
- Delete any cache file the trainer or validator writes into the dataset folder.

## Where heavy work runs

- Train and batch-evaluate on a GPU machine; use a laptop for code and smoke runs. Keep datasets, virtual environments and outputs outside cloud-synced folders.
- Keep scratch data on a Linux machine out of `/dev/shm`: it can be wiped when the user's last session logs out.

## Licence and consent

- Read each public dataset's licence and access terms before planning on it. Some national dataset portals open certain sets only to domestic accounts, and their refusal can look like a bad key.
- State the licence of the training framework and the pretrained weights in a client deliverable; some popular detector frameworks, Ultralytics YOLO among them, are AGPL-3.0.
- Keep footage of workers, client photos and members of the public on machines you control: send no faces to outside services, and treat sending a dataset to anyone as the owner's decision.

## Known failure patterns

- A pass that holds only when two sets are combined: one dataset carries the score while the other fails the bar alone. Report each source separately.
- Site validation and public test scores far apart, with very different object pixel sizes in the two sets. Compare object-size distributions before blaming the model.
- A condition confounded with its dataset (each weather condition from a different public set): the condition's effect cannot be separated from the dataset's.
- A score on training images quoted for a model whose held-out score is far lower.
- A test script that passes while the real program fails: rerun every change through the deployed pipeline's entry point.

## Hand over

With the run recorded, evaluate it with the [evaluation steps](../SKILL.md) on the held-out session, against the currently deployed model as the baseline.
