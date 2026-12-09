export function withEnglishView(mount) {
  return (context) => {
    if (context.language?.toLowerCase().split("-")[0] !== "en") return mount(context);
    return import("./english.js").then(({ mountEnglish }) => mountEnglish(mount, context));
  };
}
