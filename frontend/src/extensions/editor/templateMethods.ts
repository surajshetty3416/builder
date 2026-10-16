/**
 * The page as Builder's own renderer compiles it, for an extension that sends
 * it where Builder does not serve it, such as a print format or an email.
 */

import { getBlockObject } from "@/utils/helpers";
import type { MethodTable } from "../bridge/permissions";
import { fields, optionalText } from "../bridge/params";
import { invoke } from "../data/documentMethods";
import { findBlock } from "./blockMethods";
import { getBlocks } from "./pageMethods";

/**
 * The canvas tree, not the saved page, so the template matches the canvas
 * before a save. `blockId` compiles one subtree, without the page around it.
 */
const getTemplate = (params: unknown) => {
	const blockId = optionalText(fields(params).blockId, "blockId");
	const blocks = blockId ? [getBlockObject(findBlock(blockId))] : getBlocks();
	return invoke("builder.extensions.template.get_page_template", { blocks: JSON.stringify(blocks) });
};

export const templateMethods: MethodTable = {
	"page.getTemplate": { needs: null, run: getTemplate },
};
