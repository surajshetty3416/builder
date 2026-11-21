import { describe, expect, it, vi } from "vitest";

vi.mock("@/stores/canvasStore", () => ({ default: () => ({ activeCanvas: null, selectBlock: vi.fn() }) }));
vi.mock("@/stores/componentStore", () => ({ default: () => ({}) }));
vi.mock("@/translation", () => ({ __: (text: string) => text }));
vi.mock("frappe-ui", () => ({ toast: {}, dialog: vi.fn(), FileUploadHandler: class {} }));
vi.mock("@/utils/editorDemo", () => ({ editorDemo: {} }));

import Block from "@/block";

describe("Block.duplicateBlock", () => {
	it("shifts a copy placed in % by a % and one placed in px by px", () => {
		const pin = (blockId: string, left: string, top: string) => ({
			blockId,
			baseStyles: { position: "absolute", left, top },
		});
		const map = new Block({
			blockId: "map",
			baseStyles: { position: "relative" },
			children: [pin("percent", "38.4%", "30%"), pin("pixels", "120px", "40px")],
		} as unknown as BlockOptions);
		const [percent, pixels] = map.children;

		percent.duplicateBlock();
		pixels.duplicateBlock();

		const positions = map.children.map((block) => [block.getStyle("left"), block.getStyle("top")]);
		expect(positions).toEqual([
			["38.4%", "30%"],
			["40.4%", "32%"],
			["120px", "40px"],
			["140px", "60px"],
		]);
	});

	it("shifts a copy along the sides it is pinned to, fixed blocks too", () => {
		const block = (blockId: string, baseStyles: Record<string, string>) => ({ blockId, baseStyles });
		const card = new Block({
			blockId: "card",
			baseStyles: { position: "relative" },
			children: [
				block("badge", { position: "absolute", right: "16px", bottom: "5%" }),
				block("button", { position: "fixed", right: "24px", bottom: "24px" }),
				block("label", { position: "absolute", left: "50%", top: "8px", translate: "-50% 0" }),
			],
		} as unknown as BlockOptions);
		const [badge, button, label] = card.children;

		[badge, button, label].forEach((original) => original.duplicateBlock());

		const copies = card.children.filter((_, index) => index % 2).map((copy) => copy.baseStyles);
		expect(copies).toEqual([
			{ position: "absolute", right: "-4px", bottom: "3%" },
			{ position: "fixed", right: "4px", bottom: "4px" },
			{ position: "absolute", left: "calc(50% + 20px)", top: "28px", translate: "-50% 0" },
		]);
	});
});
