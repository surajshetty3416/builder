import DefaultTheme from "vitepress/theme";
import PageTitle from "./PageTitle.vue";
import { h } from "vue";

export default {
	extends: DefaultTheme,
	Layout() {
		return h(DefaultTheme.Layout, null, { "doc-before": () => h(PageTitle) });
	},
};
