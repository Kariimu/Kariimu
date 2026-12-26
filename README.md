<p><picture>
  <source media="(max-width: 800px) and (prefers-reduced-motion: reduce)" srcset="assets/cover-small.svg#still">
  <source media="(max-width: 800px)" srcset="assets/cover-small.svg">
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/cover.svg#still">
  <img src="assets/cover.svg" width="100%" alt="A manga page that reads right to left. Cover: Karim Ehab, technical product manager and Salla and Zid theme developer, drawn as one person split into two: suit and tie on one side, headphones and hoodie on the other. Beside it, the journey of a store in ten steps. Listen: I need a store. Spec: a pen fills in the page. Design: every screen is sketched, then inked. He asks, so who builds this? Also me. Build: code turns into a storefront, piece by piece. Test: a bug crawls out. Fix: the pen pins it down. Review: the client asks for a change and approves. Launch: the store goes live. Measure: he watches the numbers. Improve: a gallery, a calculator and bundles are added.">
</picture></p>

I'm Karim, from Egypt. I write the spec for an online store, then I build it myself, from the first requirement to the live site, with no handoff in between.

For the last two years I've run the stores and marketplace channels of a Saudi sports-equipment brand. This page reads right to left, like manga and like the stores I build.

- **[Silverback.sa](https://silverback.sa/)**, a custom Zid (Vitrin) theme with its own gallery, a flooring calculator and a build-your-own-bundle page.
- **[ThePlayroom.sa](https://theplayroom.sa/ar)**, rebuilt in React on Salla's new theme framework, with a custom gallery page.

### Five channels, one stock count

<p><picture>
  <source media="(max-width: 800px) and (prefers-reduced-motion: reduce)" srcset="assets/beast-small.svg#still">
  <source media="(max-width: 800px)" srcset="assets/beast-small.svg">
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/beast.svg#still">
  <img src="assets/beast.svg" width="100%" alt="A manga battle. A five-headed beast labelled Salla, Zid, Noon, Amazon and Trendyol roars, each head showing a different stock count for the same product. The heads argue, sold out, no, eight, and attack. Close-up of the hero's eyes: enough. Secret technique: single source of truth! Three cuts of a giant pen, and all five tags show the same number. Sync!">
</picture></p>

The same product sells on Zid, Salla, Noon, Amazon and Trendyol, and every channel has its own idea of how many are left. I work with the [Sellenvo](https://sellenvo.com/) team as product owner to fix that: one count, shared by all five.

<p><picture>
  <source media="(max-width: 800px) and (prefers-reduced-motion: reduce)" srcset="assets/house-small.svg#still">
  <source media="(max-width: 800px)" srcset="assets/house-small.svg">
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/house.svg#still">
  <img src="assets/house.svg" width="100%" alt="A manga scene: after the battle, the whole warehouse. Stock sync was only chapter one. Karim draws the plan of a house with six rooms, then one kettlebell goes through all of them, and every station carries his tag: my spec, tested. Listing: write it once, sell it everywhere. Stock: one leaves the shelf, and five channels know. Orders: five inboxes become one queue. Warehouse: three boxes look the same, but the barcode knows. Shipping: packed, labelled, gone. Then he tries to break it, one check fails, and he tests again until all five pass. The whole house lights up, one system: I define it, the team builds it, I test it.">
</picture></p>

Stock sync was only chapter one. Sellenvo is a full warehouse management system, and I help shape every step a product takes through it:

- **Listing**: write a product once, then sell it on every channel.
- **Stock**: one count for the shelf, the stores and the marketplaces.
- **Orders**: every channel's orders in one queue.
- **Warehouse**: barcodes to find and check the right box.
- **Shipping**: from packed and labelled to out the door.

I define how each part should work, the Sellenvo team builds it, and I test it until it holds.

### Side stories

<p><picture>
  <source media="(max-width: 800px) and (prefers-reduced-motion: reduce)" srcset="assets/side-small.svg#still">
  <source media="(max-width: 800px)" srcset="assets/side-small.svg">
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/side.svg#still">
  <img src="assets/side.svg" width="100%" alt="Two manga side stories. Seizure alert system: at 2:14 in the morning everyone is asleep, but the muscle sensor is not. The trace turns violent, the data runs from an ESP32 through MQTT to an LSTM model, and every caregiver gets the alert, with where to go and what to do. In the morning light someone sits by the bed: somebody came. Tennis analysis: a serve too fast for your eyes, but not for the model. It locks on to the players, the ball and the court, and draws every step and shot on a mini court with a speed board. Smash! Game, set, data.">
</picture></p>

- **[Seizure alert system](https://github.com/Kariimu/Epilepsy-Seizure-Detection-and-Notification-System)**: muscle sensors and an ESP32 stream data over MQTT to an LSTM model behind a Flask API. A Flutter app alerts the family and caregivers. 95% accuracy.
- **[Tennis analysis](https://github.com/Kariimu/Tennis-Analysis-System)**: a fine-tuned YOLOv8 model follows the players and the ball, a PyTorch network finds the court, and a mini court shows positions and speed.

### The collected volumes

<p><picture>
  <source media="(max-width: 800px) and (prefers-reduced-motion: reduce)" srcset="assets/shelf-small.svg#still">
  <source media="(max-width: 800px)" srcset="assets/shelf-small.svg">
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/shelf.svg#still">
  <img src="assets/shelf.svg" width="100%" alt="A shelf of twenty manga volumes, numbered from right to left, one per skill, in four story arcs. The storefront arc: SALLA, ZID, REACT, JAVASCRIPT, HTML &amp; CSS, RTL DESIGN. The back-end arc: PYTHON, FASTAPI, FLASK, PHP, POSTGRESQL, FIREBASE. The A.I. arc: TENSORFLOW, PYTORCH, YOLOV8, OPENCV. The tools arc: DOCKER, LINUX, GIT, POWER BI. A mouse pointer opens them one by one, until the cat asleep on the shelf wakes up and pounces. Crash! Every book goes back in order, and volume 21 is still being written.">
</picture></p>

<details>
<summary>The full list</summary>

- **E-commerce:** Salla (React themes), Zid (Vitrin themes), Noon, Amazon Seller Central, Trendyol, Sellenvo
- **Product:** requirements and specs, storefront UX, catalog management, marketplace and ads analytics
- **Front end:** HTML, CSS, JavaScript, React, responsive and RTL design
- **Back end:** Python, PHP, FastAPI, Flask, REST APIs, PostgreSQL, Firebase
- **AI and ML:** TensorFlow, PyTorch, YOLOv8, OpenCV
- **Tools and data:** Git, Docker, Linux, Power BI, Excel, Google Analytics

</details>

### Next chapter

<p><picture>
  <source media="(max-width: 800px) and (prefers-reduced-motion: reduce)" srcset="assets/end-small.svg#still">
  <source media="(max-width: 800px)" srcset="assets/end-small.svg">
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/end.svg#still">
  <img src="assets/end.svg" width="100%" alt="The last scene. The hero sits on a rooftop, seen from behind, scarf in the wind, and watches the sun set over a city of minarets and pyramids. The stores are live, and from listing to shipping, the warehouse runs as one. Night falls: the end? Then a beam lights the sky with the sign of a little shop. Somebody needs a store! His eyes: then it is not the end. He leaps off the roof across the sign, pen drawn like a sword. To be continued.">
</picture></p>

Have a store that needs a spec, a build, or both? Find me on [LinkedIn](https://linkedin.com/in/karim-ehab-29b463202).
