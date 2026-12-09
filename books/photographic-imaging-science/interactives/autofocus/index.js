import { withEnglishView } from "../common/localized-entry.js";
import { mountThreeLesson } from "../common/three-lesson.js";
import { spec } from "./lesson.js";
import { createScene } from "./scene.js";
function mount(context) {
  return mountThreeLesson(context, spec, createScene);
}

export { mountLocalized as mount };
const mountLocalized = withEnglishView(mount);
