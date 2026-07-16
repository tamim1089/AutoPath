import {themes as prismThemes} from 'prism-react-renderer';
import type {Config} from '@docusaurus/types';
import type * as Preset from '@docusaurus/preset-classic';

const config: Config = {
  title: 'AutoPath',
  tagline: '52 Weeks — AI/ML Systems + Offensive & Defensive Cyber',
  favicon: 'img/favicon.ico',

  url: 'https://autopath.netlify.app',
  baseUrl: '/',

  organizationName: 'tamim1089',
  projectName: 'AutoPath',

  onBrokenLinks: 'warn',

  i18n: {
    defaultLocale: 'en',
    locales: ['en'],
  },

  presets: [
    [
      'classic',
      {
        docs: {
          sidebarPath: './sidebars.ts',
          editUrl: 'https://github.com/tamim1089/AutoPath/blob/main/site/',
          showLastUpdateTime: true,
          showLastUpdateAuthor: true,
        },
        blog: false,
        theme: {
          customCss: './src/css/custom.css',
        },
      } satisfies Preset.Options,
    ],
  ],

  themeConfig: {
    image: 'img/docusaurus-social-card.jpg',
    colorMode: {
      respectPrefersColorScheme: true,
      defaultMode: 'dark',
    },
    navbar: {
      title: 'AutoPath',
      logo: {
        alt: 'AutoPath Logo',
        src: 'img/logo.svg',
      },
      items: [
        {
          type: 'docSidebar',
          sidebarId: 'tutorialSidebar',
          position: 'left',
          label: 'Curriculum',
        },
          // {to: '/blog', label: 'Blog', position: 'left'},
        {
          href: 'https://github.com/tamim1089/AutoPath',
          label: 'GitHub',
          position: 'right',
        },
      ],
    },
    footer: {
      style: 'dark',
      links: [
        {
          title: 'Curriculum',
          items: [
            {label: 'Phase 0: Onramp', to: '/docs/phase-week-0-the-onramp'},
            {label: 'Phase 1: Substrate', to: '/docs/phase-substrate-the-machine-compressed-but-real'},
            {label: 'Phase 2: GPU + ML', to: '/docs/phase-gpu-compute-ml-foundations'},
            {label: 'Phase 3: Transformers', to: '/docs/phase-transformer-deep-mechanistic-interpretability'},
            {label: 'All Phases', to: '/docs'},
          ],
        },
        {
          title: 'Community',
          items: [
            {label: 'GitHub', href: 'https://github.com/tamim1089/AutoPath'},
          ],
        },
        {
          title: 'More',
          items: [
            {label: 'GitHub', href: 'https://github.com/tamim1089/AutoPath'},
          ],
        },
      ],
      copyright: `Copyright © ${new Date().getFullYear()} Abdulrahman Tamim. Built with AutoPath.`,
    },
    prism: {
      theme: prismThemes.github,
      darkTheme: prismThemes.dracula,
    },
  } satisfies Preset.ThemeConfig,
};

export default config;
