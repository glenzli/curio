import { withEnglishView } from "../common/localized-entry.js";
import { mountWave } from "../wave/view.js";
function mount(context) {
  return mountWave({ ...context, aberrations: true });
}

export { mountLocalized as mount };
const mountLocalized = withEnglishView(mount);
