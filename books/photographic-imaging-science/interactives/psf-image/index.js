import { withEnglishView } from "../common/localized-entry.js";
import { mountLesson } from "../common/lesson.js";
import { spec } from "./lesson.js";
function mount(context) {
  return mountLesson(context, spec);
}

export { mountLocalized as mount };
const mountLocalized = withEnglishView(mount);
