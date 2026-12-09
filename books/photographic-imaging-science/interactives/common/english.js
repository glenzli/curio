import labels from "../../locales/en/interactive-labels.json" with { type: "json" };

const han = /\p{Script=Han}/u;
const spaces = /\s+/g;
const textAttributes = ["aria-label", "aria-description", "aria-valuetext", "title", "alt", "placeholder"];
const normalized = (value) => value.trim().replace(spaces, " ");
const escapeRegex = (text) => text.replace(/[.*+?^${}()|[\]\\]/g, "\\$&");
const templates = [];

// A slot holds a runtime value such as a unit-bearing reading or a mode name.
for (const [source, translation] of Object.entries(labels)) {
  if (!source.includes("{}")) continue;
  const literals = source.split("{}");
  if (!literals.some((value) => han.test(value))) continue;
  const regex = new RegExp(
    "^" + literals.map(escapeRegex).join("(.*?)") + "$",
    "u",
  );
  const cue = literals.reduce((best, value) => value.length > best.length ? value : best, "");
  templates.push({ regex, cue, translation });
}
templates.sort((a, b) => b.cue.length - a.cue.length);

const exactLabels = Object.keys(labels)
  .filter((key) => han.test(key) && !key.includes("{}") && key.length > 1)
  .sort((a, b) => b.length - a.length);
const compoundLabels = new RegExp(exactLabels.map(escapeRegex).join("|"), "gu");
const units = /(?<=\d)\s*([倍档波级转张帧个次条])(?!\p{Script=Han})/gu;
const cache = new Map();

export function englishText(value, nesting = 0) {
  if (typeof value !== "string" || !han.test(value)) return value;
  const source = normalized(value);
  if (Object.hasOwn(labels, source)) return labels[source];
  if (nesting > 5) return source;
  if (cache.has(source)) return cache.get(source);
  let english;
  for (const { regex, cue, translation } of templates) {
    if (!source.includes(cue)) continue;
    const match = regex.exec(source);
    if (!match) continue;
    let slot = 1;
    const candidate = translation.replaceAll("{}", () => englishText(match[slot++], nesting + 1));
    if (han.test(candidate)) continue;
    english = candidate;
    break;
  }
  english ??= source.replace(compoundLabels, (label) => labels[label]);
  english = english.replace(units, (match, unit) => labels[unit] ? ` ${labels[unit].trim()}` : match);
  english = english.replace(/^(列|行)\s*(\d+)$/u, (_, unit, number) => `${labels[unit]} ${number}`);
  english = english.replace(/([：:])\s*([开关])$/u, (_, punctuation, value) => `${punctuation} ${labels[value]}`);
  if (english !== source) {
    english = english
      .replace(/；/g, ". ").replace(/，/g, ", ").replace(/。/g, ". ")
      .replace(/：/g, ": ").replace(/（/g, " (").replace(/）/g, ")")
      .replace(/(?<=[\d)])\s*(?=[A-Za-z])/g, (space, position, text) =>
        /\d(?:e|st|nd|rd|th)/i.test(text.slice(position - 1, position + 2)) ? space : " ",
      ).trim();
  }
  if (cache.size >= 2048) cache.delete(cache.keys().next().value);
  cache.set(source, english);
  return english;
}

function localizeNode(node) {
  if (node.nodeType === 3) {
    const text = node.data;
    if (!han.test(text) || node.parentElement?.closest("style,script,textarea")) return;
    const value = englishText(text);
    const leading = text.match(/^\s*/)[0], trailing = text.match(/\s*$/)[0];
    if (value !== normalized(text)) node.data = leading + value + trailing;
    return;
  }
  if (node.nodeType === 1) {
    if (node.matches("style,script,textarea")) return;
    for (const name of textAttributes) {
      const value = node.getAttribute(name);
      const english = englishText(value);
      if (value !== english) node.setAttribute(name, english);
    }
    if (node.shadowRoot) for (const child of node.shadowRoot.childNodes) localizeNode(child);
  }
  for (const child of node.childNodes ?? []) localizeNode(child);
}

// Observe text and accessibility labels only. Input values, model data, and
// persisted preset/phase identifiers continue to use the source experiment.
export function englishView(element, signal) {
  const observed = new WeakSet();
  const observe = (root) => {
    if (observed.has(root)) return;
    observed.add(root);
    observer.observe(root, {
      subtree: true, childList: true, characterData: true,
      attributes: true, attributeFilter: textAttributes,
    });
  };
  const visit = (node) => {
    localizeNode(node);
    if (node.shadowRoot) observe(node.shadowRoot);
    for (const child of node.querySelectorAll?.("*") ?? []) {
      if (child.shadowRoot) {
        observe(child.shadowRoot);
        visit(child.shadowRoot);
      }
    }
  };
  const observer = new MutationObserver((changes) => {
    for (const change of changes) {
      const { target } = change;
      if (change.type === "attributes") {
        const value = target.getAttribute(change.attributeName);
        const english = englishText(value);
        if (english !== value) target.setAttribute(change.attributeName, english);
      } else if (change.type === "characterData") localizeNode(target);
      else for (const child of change.addedNodes) visit(child);
    }
  });
  visit(element);
  observe(element);
  signal?.addEventListener("abort", () => observer.disconnect(), { once: true });
}

function description(value) {
  if (typeof value === "string") return englishText(value);
  if (Array.isArray(value)) return value.map(description);
  if (value && typeof value === "object")
    return Object.fromEntries(Object.entries(value).map(([key, item]) => [key, description(item)]));
  return value;
}

export function mountEnglish(mount, context) {
  if (context.signal?.aborted) return;
  const session = context.session && {
    ...context.session,
    describe: (read) => context.session.describe?.(() => description(read())),
  };
  const cleanup = mount({ ...context, session });
  englishView(context.element, context.signal);
  return cleanup;
}
