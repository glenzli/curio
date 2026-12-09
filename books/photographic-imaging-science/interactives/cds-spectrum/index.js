import { withEnglishView } from "../common/localized-entry.js";
import { mountLesson } from "../common/lesson.js";
import { spec } from "./lesson.js";
const mount = (context) => mountLesson(context, spec);

export { mountLocalized as mount };
const mountLocalized = withEnglishView(mount);
