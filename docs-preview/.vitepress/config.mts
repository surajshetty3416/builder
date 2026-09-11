import { defineConfig } from "vitepress";
import container from "markdown-it-container";
import { readdirSync, readFileSync } from "node:fs";
import { join } from "node:path";
import { fileURLToPath } from "node:url";

const docs = fileURLToPath(new URL("../../docs", import.meta.url));

function frontMatter(file: string) {
	const text = readFileSync(file, "utf8");
	const match = text.match(/^---\n([\s\S]*?)\n---/);
	const meta: Record<string, string> = {};
	for (const line of match?.[1].split("\n") ?? []) {
		const [key, ...rest] = line.split(":");
		meta[key.trim()] = rest.join(":").trim().replace(/^"|"$/g, "");
	}
	return meta;
}

function sectionItems(dir: string) {
	return readdirSync(join(docs, dir))
		.filter((f) => f.endsWith(".md") && f !== "index.md")
		.map((f) => ({ file: f, meta: frontMatter(join(docs, dir, f)) }))
		.sort((a, b) => Number(a.meta.sidebar_position || 999) - Number(b.meta.sidebar_position || 999))
		.map(({ file, meta }) => ({ text: meta.title, link: `/${dir}/${meta.slug || file.replace(/\.md$/, "")}` }));
}

function sidebar() {
	const config = JSON.parse(readFileSync(join(docs, ".wiki.json"), "utf8"));
	return config.sidebar
		.filter((entry: any) => entry.autogenerate)
		.map((entry: any) => ({
			text: entry.label,
			link: `/${entry.autogenerate.directory}/`,
			collapsed: false,
			items: sectionItems(entry.autogenerate.directory),
		}));
}

const callouts = ["note", "tip", "caution", "danger"];
const vitepressClass: Record<string, string> = { note: "info", tip: "tip", caution: "warning", danger: "danger" };

export default defineConfig({
	title: "Frappe Builder",
	description: "Local preview of the Builder documentation",
	srcDir: "../docs",
	base: "/builder/",
	cleanUrls: true,
	ignoreDeadLinks: true,
	vite: { server: { allowedHosts: true } },
	themeConfig: {
		sidebar: sidebar(),
		outline: { level: [2, 3], label: "On this page" },
		search: { provider: "local" },
		docFooter: { prev: "Previous", next: "Next" },
	},
	markdown: {
		config(md) {
			// clips are embedded with the raw GitHub URL for the wiki; serve the local file in the preview
			const raw = "https://raw.githubusercontent.com/frappe/builder/develop/docs/";
			const html = md.renderer.rules.html_block!;
			md.renderer.rules.html_block = (tokens, idx, options, env, self) => {
				tokens[idx].content = tokens[idx].content.split(raw).join("/builder/");
				return html(tokens, idx, options, env, self);
			};
			for (const name of callouts) {
				md.use(container, name, {
					validate: (params: string) => new RegExp(`^${name}(\\[.*\\])?\\s*$`).test(params.trim()),
					render(tokens: any[], idx: number) {
						const token = tokens[idx];
						if (token.nesting !== 1) return "</div>\n";
						const title = token.info.trim().match(/\[(.*)\]/)?.[1] ?? name.toUpperCase();
						return `<div class="${vitepressClass[name]} custom-block"><p class="custom-block-title">${title}</p>\n`;
					},
				});
			}
		},
	},
});
