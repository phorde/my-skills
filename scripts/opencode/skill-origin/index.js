import { realpathSync } from "node:fs";

export default {
  id: "catalog-skill-origin",

  async setup(ctx) {
    const entrypoints = ctx.options.entrypoints;

    await ctx.permission.hook("evaluate", async (event) => {
      if (event.action !== "skill" || event.effect === "deny") return;
      const { data } = await ctx.skill.list();

      const approved = event.resources.every((id) => {
        const expected = entrypoints[id];
        const skill = data.find((entry) => entry.id === id);
        try {
          return typeof expected === "string" && skill && realpathSync(skill.path) === expected;
        } catch {
          return false;
        }
      });

      if (!approved) {
        event.effect = "deny";
        event.message = "Skill origin differs from the approved skills catalog";
      }
    });
  },
};
