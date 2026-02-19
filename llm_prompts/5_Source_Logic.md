# Context Chunk: Source Logic

### File: .gitignore
```gitignore
node_modules
dist/
build/
.DS_Store
.clasp*.json
*.tgz

```

### File: README.md
```md
<!--
Copyright 2023 Google LLC

Licensed under the Apache License, Version 2.0 (the "License");
you may not use this file except in compliance with the License.
You may obtain a copy of the License at

      http://www.apache.org/licenses/LICENSE-2.0

Unless required by applicable law or agreed to in writing, software
distributed under the License is distributed on an "AS IS" BASIS,
WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
See the License for the specific language governing permissions and
limitations under the License.
-->

<img align="left" width="150" src="assets/images/logo.png" alt="adios logo" /><br />

# Adios: One-stop solution for Google Ads image assets management

[![GitHub last commit](https://img.shields.io/github/last-commit/google-marketing-solutions/adios)](https://github.com/google-marketing-solutions/adios/commits)
![GitHub Release](https://img.shields.io/github/v/release/google-marketing-solutions/adios)
[![Code Style: Google](https://img.shields.io/badge/code%20style-google-blueviolet.svg)](https://github.com/google/gts)
[![GitHub License](https://img.shields.io/github/license/google-marketing-solutions/adios)](https://github.com/google-marketing-solutions/adios/blob/main/LICENSE)
[![Contributors](https://img.shields.io/github/contributors/google-marketing-solutions/adios)](https://github.com/google-marketing-solutions/adios/graphs/contributors)

https://github.com/google-marketing-solutions/adios/assets/3335483/71be79f8-8393-444f-961a-ced8316df6d2

## Overview

**Adios** is the open-source solution that streamlines your image asset management. Effortlessly upload your existing images in bulk and link them directly to relevant ad groups. Don't have images? No problem! **Adios** harnesses the power of AI to generate personalized, high-quality images tailored to your specific ad group context, boosting your campaign's visual appeal and performance.

To generate images Adios uses the recent [Imagen](https://cloud.google.com/vertex-ai/docs/generative-ai/image/overview) model on Google Cloud's [Vertex AI](https://cloud.google.com/vertex-ai/) platform.

## Case Study

You can find [Adios case study in German](https://www.thinkwithgoogle.com/intl/de-de/marketing-strategien/automatisierung/tourlane-generative-ki/) (or you can try [Google Translate version](https://www-thinkwithgoogle-com.translate.goog/intl/de-de/marketing-strategien/automatisierung/tourlane-generative-ki/?_x_tr_sl=de&_x_tr_tl=en&_x_tr_hl=en&_x_tr_pto=in,wapp), just select your preferred language in the top menu).

## The Challenge

Google Ads customers with extensive ad group structures often face challenges in managing image assets effectively. Maintaining high-quality, relevant images for thousands, or even millions, of niche ad groups can be a daunting task. The current Google Ads UI lacks the tools to streamline bulk image uploads and management, making the process time-consuming and inefficient. This can hinder marketers' efforts to personalize image extensions and optimize their campaigns at scale.

## The Approach

In close collaboration with several advertisers, our team developed a custom solution to address these challenges: **Adios**.

## The Solution

Here are some of Adios's powerful features:

- **Generate at scale**: Leverage the power of Generative AI on Google Cloud to create thousands or even millions of images tailored to your ad groups. With minimal code adjustments, you can integrate almost any Generative AI API for unparalleled flexibility.
- **Automate asset management**: Effortlessly upload and manage your image assets in Google Ads, whether you've generated them with Adios or already have them on hand.
- **Optional manual validation**: Ensure optimal quality by manually reviewing generated images before they go live in your campaigns.
- **Seamless A/B testing**: Easily create Google Ads experiments to compare the performance of your new image assets against your existing setup, optimizing click-through rates and campaign success.

## Releases & features

### Adios v1.3

Features:

- Increased configuration flexibility in the 'Config' sheet. Now you can easily change AI models, GCP region, and other settings without editing the code.
- Improved the stability and reliability of Gen API interactions. The tool now automatically retries failed requests, ensuring a smoother and more robust user experience.
- Improved documentation in the Config sheet and on GitHub ([README](README.md)) to provide clearer guidance and support.

### Adios v1.2

Features:

- [Enhanced Triggers](#enhanced-triggers): Optimized how long-running services operate, addressing execution time limits for large-scale ad group processing. (See Google Apps Script [quotas for details](https://developers.google.com/apps-script/guides/services/quotas#current_limitations)).
- [Google Ads API Mocks](#google-ads-api-mocks): Experiment with Adios features and functionality without needing a Google Ads account.
- Text-to-Image prompt generation has been switched to Gemini 1.5 Flash.
- The Google Ads API has been upgraded to version 17.

### Adios v1.1

https://github.com/google-marketing-solutions/adios/assets/3335483/9be71a1a-43da-49ba-b203-598e797f1d64

Features:

- Automatic, AI ([Gemini](https://cloud.google.com/vertex-ai/generative-ai/docs/multimodal/overview)) based image policy validation. Now you can write your brand, company, _you name it_ ads policies as a text and the generated image will be validated against those policies.
- Ad Group names translations. Now you can translate your ad group names (or parts of them) e.g. into better text-to-image prompts.
- Keyword based image generation. Previously you could generate images only based on the ad group names.

### Adios v1.0

Features:

- Generate image assets (ad group level) based on the ad group names
- Image validation UI (validate manually generated images before uploading to Google Ads).
- Upload generated assets to the Google Ads assets library.
- Link uploaded assets to the respective ad groups.
- One click creation of the Google Ads experiments to test performance of the uploaded assets.

Note: these features can be used separately, e.g. you can just upload images to the assets library (if you don't want to generate images, but only to sync your existing assets with your Google Ads account).

## Installation Guide

https://github.com/google-marketing-solutions/adios/assets/3335483/f22172d3-38f1-4fdb-b366-67a33700180e

1. Make a copy of the [template Spreadsheet: Adios v1.3](https://docs.google.com/spreadsheets/d/1e4OXlUaAYI1B0n7j5WOGEbzNsmAAFfkGg8rXZXejk3c/edit?usp=sharing) (in the main menu `File > Make a copy`). Earlier versions:

   - [Adios v1.2](https://docs.google.com/spreadsheets/d/1DUNphGZIRL6mPDyrqgXErL-7p-gs0WmTqIjZl2ZXdSM/edit?usp=sharing)
   - [Adios v1.1](https://docs.google.com/spreadsheets/d/1A0UbhSiF1ox47WUbA4VZ4oh4WlwzbRbkuQHQshHNWiU/edit?usp=sharing&resourcekey=0-283C6nDIyps8TKhcgtxXeQ)
   - [Adios 1.0](https://docs.google.com/spreadsheets/d/1YnFCTif5ruLqs4qJIMcJmvejMEhvFHBzkBwfDp_oWRE/edit?resourcekey=0-mj_eJDv4XRwv2zwOJnYXug)

1. Create or use an existing [Google Cloud Platform](https://console.cloud.google.com/) (GCP) project

   - Ensure that billing is enabled on the project
   - Enable the [Google Ads API](https://console.cloud.google.com/apis/api/googleads.googleapis.com)
   - Enable the [Cloud Storage API](https://console.cloud.google.com/apis/api/storage.googleapis.com)
   - Configure [OAuth consent](https://console.cloud.google.com/apis/credentials/consent) (if you haven't done before for this project)
   - If you would like to generate images, make sure that you have access to the [Vertex AI API](https://cloud.google.com/vertex-ai/docs/generative-ai/image/overview)

1. On the copied Spreadsheet, open Extensions > Apps Script

1. Go to Project Settings and [change the GCP project](https://developers.google.com/apps-script/guides/cloud-platform-projects).
   Learn how to [determine the project **number**](https://developers.google.com/apps-script/guides/cloud-platform-projects#determine_the_id_number_of_a_standard)

1. Fill in the required configuration in the Spreadsheet, as instructed in the comments

1. Now you can run or schedule the Adios services using the Adios menu

## Configuration

Adios' configuration parameters are primarily located in the default "Config" sheet of the [template spreadsheet](#installation-guide). It is essential to complete the configuration before using Adios.

Mandatory fields:

- GCP Project Specific Parameters
  - GCP Project
  - GCS Bucket
- Google Ads Specific Parameters (in case you use [Mocks](#google-ads-api-mocks), this is not required)
  - Google Ads API Key (aka "developer token")
  - Account ID, Manager Account ID, Campaign IDs

Other Parameters:

- **Preset Parameters**: Several parameters in the "Config" sheet come with preset values. You can modify these if needed based on your specific requirements.
- **Optional Parameters**: Adios offers additional optional parameters to fine-tune its behavior.

## Assets generation

Notes:

- this step is not required if you already have the assets.
- starting from Adios v1.1 you can generate assets based on ad group keywords (check this [video](https://github.com/google-marketing-solutions/adios/assets/3335483/9be71a1a-43da-49ba-b203-598e797f1d64)).

https://github.com/google-marketing-solutions/adios/assets/3335483/72db55da-7ed1-47bb-8daf-b61d50fb1ea7

## Google Ads API Mocks

Want to try out image generation without real ad groups? Simulate them easily with a spreadsheet:

- **Configure Adios**: In the "Config" sheet, add a variable named "Google Ads Mock Sheet". Choose a name for your mock sheet (e.g., "Mock") and set it as the value for this variable.
- **Create Your Mock Data**: Create a new sheet with the name you chose (e.g., "Mock"). Make sure it has two columns:
  - "Ad Group Name": Enter a name for each simulated ad group.
  - "Keywords": List the keywords associated with each ad group (comma separated).

Adios will treat this as your ad group data for image generation, and you can find the generated images in your GCS bucket under `<Your Bucket>/Mock/...`.

## Assets upload and linking to Add Groups

https://github.com/google-marketing-solutions/adios/assets/3335483/da5ed888-38c2-49a2-b53d-1b0926b524c2

## Testing performance of the generated assets

Many advertisers want to measure the impact of adding generated assets.
This can be properly done only with an A/B test where the traffic is split between:

- Variant A: generated assets are added on the ad group level
- Variant B: previous ads configuration (most probably one of the following: no image assets at all or image assets added on campaign/account level)

Adios can create such tests for you in the form of
[Google Ads Experiments](https://support.google.com/google-ads/answer/6261395?hl=en) with a click of a button.

### How to implement the experiments

https://github.com/google-marketing-solutions/adios/assets/3335483/3c7820a1-6f2e-41e3-8a77-b3204e97d280

- Step 1: Generate new image assets, upload them to the assets library and link
  them to the ad groups (please check the main menu "Adios > Run > ...")
- Step 2: Create experiments (one for each campaign configured in the `Campaign IDs` of "Config" sheet) by running "Adios > Run > Create experiments"

As a result you will be able to see newly created experiments in the
[Experiments](https://ads.google.com/aw/experiments/all) section of your Google Ads account.

### Keep in mind

1. Please consider the limitations of Google Ads experiments,
   especially remember that you can run only one experiment per campaign simultaneously.
   So if you already have running experiments for the selected campaigns, you won't
   be able to run a new one for those campaigns. You can check running experiments
   [here](https://ads.google.com/aw/experiments/all).

2. If you make changes to your original campaign, those changes won’t be reflected
   on your experiment. Making changes to either your original campaign or experiment
   while your experiment is running may make it harder to interpret your results.

## Using the Validation UI

Adios provides an optional UI for users to check the generated images and approve/reject them before uploading them to the Google Ads account.

https://github.com/google-marketing-solutions/adios/assets/3335483/d3b15133-6f9e-4057-8fd7-b4ac77aff954

You can use it as follows:

1. Ensure that there is a set `Validated DIR` in the configuration Spreadsheet (e.g. `VALIDATED`)

   This is the name for the directory in the GCS bucket, where approved images will be saved. Disapproved images will be saved to the directory specified in `Disapproved DIR`.

1. In the Spreadsheet, open Extensions > Apps Script

1. Click Deploy > Test deployments

1. Open the URL under Web App

You can click the images pending validation (the ones with the yellow status icon) and approve or reject them using the buttons on the top-right.

## Development Guide

If you'd like to make your own changes to the solution or contribute to it, you can run the code as follows:

1. Follow the steps outlined in our [Contributing Guide](CONTRIBUTING)

1. Clone this repository

   ```
   git clone https://github.com/google-marketing-solutions/adios.git
   ```

1. Go to the newly created folder

   ```
   cd adios
   ```

1. Install dependencies

   ```
   npm install
   ```

1. Make a copy of the [template Spreadsheet](https://docs.google.com/spreadsheets/d/1YnFCTif5ruLqs4qJIMcJmvejMEhvFHBzkBwfDp_oWRE/copy?resourcekey=0-mj_eJDv4XRwv2zwOJnYXug)

1. On the copied Spreadsheet, open Extensions > Apps Script

1. Copy the Apps Script ID. For example:

   > script.google.com/[...]/projects/_<SCRIPT_ID>_/edit

1. Enable the Google Apps Script API (if you haven't done it before)
   <https://script.google.com/home/usersettings>

1. Initialize ASIDE

   ```
   npx @google/aside init && rm test/example-module.test.ts
   ```

   - **Don't replace or overwrite any of the files if asked to**

   - When prompted for the Script ID, enter the ID you copied in the previous step

   - (optional) If you would like to have a different environment for development and for production, make another copy of the template Spreadsheet and enter the Apps Script ID when prompted for a Script ID for production environment

1. Build the code

   ```
   npm run build
   ```

1. (optional) Run the UI locally

   It is possible to run the Angular validation UI locally.

   However, the functions which are supposed to run on the Apps Script back-end (`google.script.run`) cannot run locally, so there is a mock service for API calls ([api-calls.mock.service.ts](src/ui/src/app/api-calls/api-calls.mock.service.ts)) which mocks API responses (e.g. from Google Ads API) to test locally.

   Start the UI locally by running:

   ```
   npm run serve-ui
   ```

1. Deploy to Apps Script

   To deploy to the development environment run

   ```
   npm run deploy
   ```

   (optional) To deploy to the production environment run

   ```
   npm run deploy:prod
   ```

## Enhanced Triggers

Advertisers with extensive Google Ads accounts often face challenges when processing large numbers of ad groups. Time constraints, like the [6-minute limit](https://developers.google.com/apps-script/guides/services/quotas#current_limitations) on Apps Script execution, can interrupt these tasks.

Adios v1.2 introduces a new approach for our long-running services (like image generation or upload) to tackle this issue:

- The service begins processing your ad group list.
- One minute before the time limit, it saves its progress and sets a timer to resume in 2 minutes.
- When the timer goes off, a fresh instance of the service picks up right where the previous one left off, ensuring seamless operation.

You can explore the core logic behind this feature in [our source code](src/triggerable.ts).

## Disclaimer

**This is not an official Google product.**

```

### File: rollup.config.mjs
```mjs
/**
 * Copyright 2023 Google LLC
 *
 * Licensed under the Apache License, Version 2.0 (the "License");
 * you may not use this file except in compliance with the License.
 * You may obtain a copy of the License at
 *
 *       http://www.apache.org/licenses/LICENSE-2.0
 *
 * Unless required by applicable law or agreed to in writing, software
 * distributed under the License is distributed on an "AS IS" BASIS,
 * WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
 * See the License for the specific language governing permissions and
 * limitations under the License.
 */
import typescript from 'rollup-plugin-typescript2';
import cleanup from 'rollup-plugin-cleanup';
import license from 'rollup-plugin-license';
import { fileURLToPath } from 'url';

export default {
  input: 'src/index.ts',
  output: {
    dir: 'dist',
    format: 'esm',
  },
  plugins: [
    cleanup({ comments: 'none', extensions: ['.ts'] }),
    license({
      banner: {
        content: {
          file: fileURLToPath(new URL('license-header.txt', import.meta.url)),
        },
      },
    }),
    typescript(),
  ],
  context: 'this',
};

```

### File: tsconfig.json
```json
{
  "compilerOptions": {
    "target": "es2020",
    "module": "es2020",
    "lib": [
      "es2020",
      "ES2021.String",
      "dom"
    ],
    "moduleResolution": "node",
    "outDir": "dist",
    "rootDir": ".",
    "strict": true,
    "esModuleInterop": true,
    "skipLibCheck": true,
    "forceConsistentCasingInFileNames": true,
    "resolveJsonModule": true,
    "allowUnreachableCode": false,
    "allowUnusedLabels": false
  },
  "include": ["src/**/*", "test/**/*", "rollup.config.mjs"]
}

```

### File: .vscode\tasks.json
```json
{
	"version": "2.0.0",
	"tasks": [
    {
      "type": "npm",
      "script": "deploy",
      "problemMatcher": [],
      "label": "npm: deploy",
      "detail": "npm run lint && npm run test && npm run build && ncp .clasp-dev.json .clasp.json && clasp push -f"
    }
  ]
}

```

### File: src\config.ts
```ts
/**
 * Copyright 2023 Google LLC
 *
 * Licensed under the Apache License, Version 2.0 (the "License");
 * you may not use this file except in compliance with the License.
 * You may obtain a copy of the License at
 *
 *       http://www.apache.org/licenses/LICENSE-2.0
 *
 * Unless required by applicable law or agreed to in writing, software
 * distributed under the License is distributed on an "AS IS" BASIS,
 * WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
 * See the License for the specific language governing permissions and
 * limitations under the License.
 */
interface Config {
  'Ads API Key': string;
  'Manager ID': string;
  'Account ID': string;
  'Campaign IDs': string;
  'CTR Threshold': number;
  'Impression Threshold': number;
  'ImgGen Prompt': string;
  'ImgGen Prompt Suffix': string;
  'Number of images per Ad Group': number;
  'GCP Project': string;
  'GCS Bucket': string;
  'Max. bad images': number;
  'Disapproved DIR': string;
  'Bad performance DIR': string;
  'Uploaded DIR': string;
  'Generated DIR': string;
  'Validated DIR': string;
  'Rejected DIR': string;
  'Ad Group Name Regex': string;
  'Image Validation Prompt': string;
  'Adios Mode': string;
  'Text Prompt Context': string;
  'Text Prompt': string;
  'Text Prompt Suffix': string;
  'Prompt translations sheet': string;
  'Google Ads Mock Sheet': string;
  'GCP Region'?: string;
  'VertexAI Api Domain Part'?: string;
  'Gemini Model'?: string;
  'Image Generation Model'?: string;
}

export const sheet =
  SpreadsheetApp.getActiveSpreadsheet().getSheetByName('Config')!;
const DEFAULT_CONFIG = {
  'Ads API Key': '',
  'Manager ID': '',
  'Account ID': '',
  'Campaign IDs': '',
  'CTR Threshold': 0,
  'Impression Threshold': 0,
  'ImgGen Prompt': '${name}',
  'ImgGen Prompt Suffix': 'HDR, taken by professional',
  'Number of images per Ad Group': 0,
  'GCP Project': '',
  'GCS Bucket': '',
  'Max. bad images': 0,
  'Disapproved DIR': '',
  'Bad performance DIR': '',
  'Uploaded DIR': '',
  'Generated DIR': '',
  'Validated DIR': '',
  'Rejected DIR': '',
  'Image Validation Prompt': '',
  'Ad Group Name Regex': '^(?<name>.*)$', // capture everything by default
  'Adios Mode': '',
  'Text Prompt Context': '',
  'Text Prompt': '',
  'Text Prompt Suffix': '',
  'Prompt translations sheet': '',
  'Google Ads Mock Sheet': '',
  'GCP Region': undefined,
  'VertexAI Api Domain Part': undefined,
  'Gemini Model': undefined,
  'Image Generation Model': undefined,
};

export const ADIOS_MODES = {
  AD_GROUP: 'AdGroup Name',
  KEYWORDS: 'AdGroup Keywords',
};
export const ADIOS_MODE_CELL = 'B6';

export const CONFIG: Config =
  sheet
    ?.getRange('A2:B')
    .getDisplayValues()
    .filter(e => e[0])
    .reduce((res, e) => {
      return { ...res, [e[0]]: e[1] };
    }, DEFAULT_CONFIG) ?? DEFAULT_CONFIG;

```

### File: src\experiments-service.ts
```ts
/**
 * Copyright 2023 Google LLC
 *
 * Licensed under the Apache License, Version 2.0 (the "License");
 * you may not use this file except in compliance with the License.
 * You may obtain a copy of the License at
 *
 *       http://www.apache.org/licenses/LICENSE-2.0
 *
 * Unless required by applicable law or agreed to in writing, software
 * distributed under the License is distributed on an "AS IS" BASIS,
 * WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
 * See the License for the specific language governing permissions and
 * limitations under the License.
 */
import { CONFIG } from './config';
import { GoogleAdsApi } from './google-ads-api';

export class ExperimentsService {
  private readonly _googleAdsApi;
  private _campaigns: string[];

  constructor(private readonly _campaignsCsv: string) {
    this._campaigns = this._campaignsCsv
      .split(',')
      .map(e => e.trim())
      .filter(e => e);

    this._googleAdsApi = new GoogleAdsApi(
      CONFIG['Ads API Key'],
      CONFIG['Manager ID'],
      CONFIG['Account ID']
    );
  }

  run() {
    Logger.log(
      `Starting creation of experiments for ${this._campaigns.length} campaigns.`
    );

    // Since it is not possible to create experiments for the campaigns under
    // running experiments we filter out those campaigns.
    const eligibleCampaigns =
      this._googleAdsApi.filterOutCampaignsWithExperiments(this._campaigns);
    Logger.log(
      `Found ${eligibleCampaigns.length} eligible campaigns: (${eligibleCampaigns})`
    );

    const notEligibleCampaigns = this._campaigns.filter(
      e => !eligibleCampaigns.includes(e)
    );
    if (notEligibleCampaigns.length) {
      Logger.log(
        `*Note*: Experiments for the campaigns "${notEligibleCampaigns}" already 
        exist, cannot create new ones. Try switching off the experiments or wait 
        untill they are finished`
      );
    }

    for (const campaignId of eligibleCampaigns) {
      Logger.log(`Creating experiment for campaign ${campaignId}.`);

      const experiment = this._googleAdsApi.createExperiment(campaignId);
      Logger.log(`Experiment draft was created: ${experiment}`);

      const experimentArms = this._googleAdsApi.createExperimentArms(
        CONFIG['Account ID'],
        campaignId,
        experiment
      );
      Logger.log(
        `Experiment arms were created: ${JSON.stringify(experimentArms)}`
      );

      const campaignCopy =
        experimentArms.results[1].experimentArm.inDesignCampaigns[0];
      Logger.log(
        `Automatically created copy of the initial campaign: ${campaignCopy}`
      );

      const assetsToRemove = this._googleAdsApi
        .getAdGroupAssetsForCampaign(campaignCopy)
        .map(e => e.adGroupAsset.resourceName);
      Logger.log(
        `Following ${assetsToRemove.length} assets will be removed: ${assetsToRemove}`
      );

      Logger.log(
        'Assets removed: ' +
          JSON.stringify(
            this._googleAdsApi.removeAssetsFromAdGroup(assetsToRemove)
          )
      );

      Logger.log(
        'Scheduled the experiment: ' +
          JSON.stringify(this._googleAdsApi.scheduleExperiment(experiment))
      );
    }

    Logger.log('Finished creating all experiments.');
  }
}

function runExperimentsService() {
  const experimentsService = new ExperimentsService(CONFIG['Campaign IDs']);
  experimentsService.run();
}

```

### File: src\frontend-helper.ts
```ts
/**
 * Copyright 2023 Google LLC
 *
 * Licensed under the Apache License, Version 2.0 (the "License");
 * you may not use this file except in compliance with the License.
 * You may obtain a copy of the License at
 *
 *       http://www.apache.org/licenses/LICENSE-2.0
 *
 * Unless required by applicable law or agreed to in writing, software
 * distributed under the License is distributed on an "AS IS" BASIS,
 * WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
 * See the License for the specific language governing permissions and
 * limitations under the License.
 */
import { CONFIG } from './config';
import { GcsApi } from './gcs-api';
import {
  ImagePolicyViolations,
  PolicyViolation,
  POLICY_VIOLATIONS_FILE,
} from './gemini-validation-service';
import { GoogleAdsApiFactory } from './google-ads-api-mock';

export const FRONTEND_HELPER = null;

export enum IMAGE_STATUS {
  GENERATED = 'Generated',
  VALIDATED = 'Validated',
  UPLOADED = 'Uploaded',
  DISAPPROVED = 'Disapproved',
  BAD_PERFORMANCE = 'Bad performance',
  REJECTED = 'Manually rejected',
}

export interface AdGroup {
  name: string;
  id: string;
  images: Image[];
}

export interface ImageIssue {
  message: string;
  description: string;
}

export interface Image {
  filename: string;
  url: string;
  status: IMAGE_STATUS;
  selected?: boolean;
  issues?: ImageIssue[];
}

const gcsApi = new GcsApi(CONFIG['GCS Bucket']);

const getData = () => {
  const gcsImages = gcsApi.listAllImages(GoogleAdsApiFactory.getAdsAccountId());
  const adGroups: { [id: string]: Image[] } = {};
  if (!gcsImages.items) {
    return [];
  }

  gcsImages.items.forEach(e => {
    const statusFolder = e.name.split('/')[2];
    let status: IMAGE_STATUS | null = null;
    switch (statusFolder) {
      case CONFIG['Generated DIR']:
        status = IMAGE_STATUS.GENERATED;
        break;
      case CONFIG['Uploaded DIR']:
        status = IMAGE_STATUS.UPLOADED;
        break;
      case CONFIG['Validated DIR']:
        status = IMAGE_STATUS.VALIDATED;
        break;
      case CONFIG['Disapproved DIR']:
        status = IMAGE_STATUS.DISAPPROVED;
        break;
      case CONFIG['Bad performance DIR']:
        status = IMAGE_STATUS.BAD_PERFORMANCE;
        break;
      case CONFIG['Rejected DIR']:
        status = IMAGE_STATUS.REJECTED;
        break;
      default:
        break;
    }
    if (!status) {
      return;
    }
    const filename = e.name.split('/')[3];
    const adGroupId = filename.split('|')[0];
    if (!adGroups[adGroupId]) {
      adGroups[adGroupId] = [];
    }

    const issues = PolicyStatusByAdGroup.getIssues(adGroupId, filename);

    adGroups[adGroupId].push({
      filename,
      url: `https://storage.mtls.cloud.google.com/${CONFIG['GCS Bucket']}/${e.name}`,
      status,
      issues,
    });
  });
  const result: AdGroup[] = [];
  for (const [adGroupId, images] of Object.entries(adGroups)) {
    result.push({
      id: adGroupId,
      name: images[0].filename.split('|').slice(1, -1).join('|'),
      images,
    });
  }
  return result;
};

const setImageStatus = (images: Image[], status: IMAGE_STATUS) => {
  const gcsApi = new GcsApi(CONFIG['GCS Bucket']);
  images.forEach(image => {
    const adGroupId = image.filename.split('|')[0];
    gcsApi.moveImage(
      GoogleAdsApiFactory.getAdsAccountId(),
      adGroupId,
      image.filename,
      CONFIG['Generated DIR'],
      status === IMAGE_STATUS.VALIDATED
        ? CONFIG['Validated DIR']
        : CONFIG['Rejected DIR']
    );
  });
};

class PolicyStatusByAdGroup {
  /**
   * @property {Object} adGroupIssues Cache for the issues related to the
   *  specific ad group.
   */
  static adGroupIssues: {
    [adGroupId: string]: { [filename: string]: PolicyViolation[] };
  } = {};

  static getIssues(adGroupId: string, filename: string) {
    if (!(adGroupId in PolicyStatusByAdGroup.adGroupIssues)) {
      PolicyStatusByAdGroup.adGroupIssues[adGroupId] =
        PolicyStatusByAdGroup.getIssuesFromJson(adGroupId);
    }

    return filename in PolicyStatusByAdGroup.adGroupIssues[adGroupId]
      ? PolicyStatusByAdGroup.policyViolationsToImageIssues(
          PolicyStatusByAdGroup.adGroupIssues[adGroupId][filename]
        )
      : [];
  }

  static policyViolationsToImageIssues(policyViolations: PolicyViolation[]) {
    return policyViolations.map(pv => ({
      message: `Policy violation: "${pv.policy}"`,
      description: pv.reasoning,
    }));
  }

  static getIssuesFromJson(adGroupId: string): {
    [filename: string]: PolicyViolation[];
  } {
    const fullName = `${GoogleAdsApiFactory.getAdsAccountId()}/${adGroupId}/${
      CONFIG['Generated DIR']
    }/${POLICY_VIOLATIONS_FILE}`;

    try {
      const json = JSON.parse(gcsApi.getFile(fullName, true).toString());

      return json.reduce(
        (accumulator: any, currentValue: ImagePolicyViolations) => ({
          ...accumulator,
          [currentValue.image]: currentValue.violations,
        }),
        {}
      );
    } catch (e) {
      Logger.log(e);
      return {};
    }
  }
}

```

### File: src\gcs-api.ts
```ts
/**
 * Copyright 2023 Google LLC
 *
 * Licensed under the Apache License, Version 2.0 (the "License");
 * you may not use this file except in compliance with the License.
 * You may obtain a copy of the License at
 *
 *       http://www.apache.org/licenses/LICENSE-2.0
 *
 * Unless required by applicable law or agreed to in writing, software
 * distributed under the License is distributed on an "AS IS" BASIS,
 * WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
 * See the License for the specific language governing permissions and
 * limitations under the License.
 */

export class GcsApi {
  private readonly _BASE_PATH: string;
  private readonly _bucket: string;

  constructor(bucket: string) {
    this._BASE_PATH = `https://storage.googleapis.com`;
    this._bucket = bucket;
  }

  uploadFile(content: string, gcsPath: string) {
    const url = `${this._BASE_PATH}/upload/storage/v1/b/${this._bucket}/o?uploadType=media&name=${gcsPath}`;
    const accessToken = ScriptApp.getOAuthToken();

    const response = UrlFetchApp.fetch(url, {
      method: 'post',
      contentType: 'application/json',
      payload: content,
      muteHttpExceptions: true,
      headers: {
        Authorization: `Bearer ${accessToken}`,
      },
    });

    const result = JSON.parse(response.getContentText());
    return `https://storage.cloud.google.com/${result.bucket}/${result.name}`;
  }

  uploadImage(
    blob: GoogleAppsScript.Base.Blob,
    name: string,
    folderName: string
  ): string {
    const fullName = encodeURIComponent(`${folderName}/${name}`);
    const url = `${this._BASE_PATH}/upload/storage/v1/b/${this._bucket}/o?uploadType=media&name=${fullName}`;
    const bytes = blob.getBytes();
    const accessToken = ScriptApp.getOAuthToken();

    const response = UrlFetchApp.fetch(url, {
      method: 'post',
      contentType: blob.getContentType(),
      payload: bytes,
      muteHttpExceptions: true,
      headers: {
        Authorization: `Bearer ${accessToken}`,
      },
    });

    const result = JSON.parse(response.getContentText());
    return `https://storage.cloud.google.com/${result.bucket}/${result.name}`;
  }

  listImages(
    accountId: string,
    adGroupId: string,
    imageStatusFolders: string[]
  ) {
    const imageDirs = imageStatusFolders.join(',');

    // We want to exclude *.json metadata files
    const matchGlob = `${accountId}/${adGroupId}/{${imageDirs}}/*[^jJ][^sS][^oO][^nN]`;

    const url = `${this._BASE_PATH}/storage/v1/b/${
      this._bucket
    }/o?matchGlob=${encodeURIComponent(matchGlob)}`;
    const accessToken = ScriptApp.getOAuthToken();

    const response = UrlFetchApp.fetch(url, {
      method: 'get',
      muteHttpExceptions: true,
      headers: {
        Authorization: `Bearer ${accessToken}`,
      },
    });

    const result: GoogleCloud.Storage.ListResponse = JSON.parse(
      response.getContentText()
    );
    return result;
  }

  listAllImages(accountId: string) {
    return this.listImages(accountId, '*', ['*']);
  }

  getFile(fileName: string, isTextFile = false) {
    const url = `${this._BASE_PATH}/storage/v1/b/${
      this._bucket
    }/o/${encodeURIComponent(fileName)}?alt=media`;
    const accessToken = ScriptApp.getOAuthToken();
    const response = UrlFetchApp.fetch(url, {
      method: 'get',
      muteHttpExceptions: true,
      headers: {
        Authorization: `Bearer ${accessToken}`,
      },
    });

    if (isTextFile) {
      return response.getContentText();
    }

    return response.getContent();
  }

  countImages(
    accountId: string,
    adGroupId: string,
    imageTypes: string[]
  ): number {
    const result = this.listImages(accountId, adGroupId, imageTypes);
    return result.items?.length || 0;
  }

  getImages(accountId: string, adGroupId: string, imageTypes: string[]) {
    const imageList = this.listImages(accountId, adGroupId, imageTypes);
    if (!imageList?.items?.length) {
      return [];
    }
    const images = imageList.items.map(e => {
      return {
        name: e.name.split('/').slice(-1)[0],
        fullName: e.name,
        content: this.getFile(e.name),
      };
    });
    return images;
  }

  _deleteImage(
    accountId: string,
    adGroupId: string,
    fromDir: string,
    fileName: string
  ) {
    const objectPath = encodeURIComponent(
      `${accountId}/${adGroupId}/${fromDir}/${fileName}`
    );
    const url = `${this._BASE_PATH}/storage/v1/b/${this._bucket}/o/${objectPath}`;
    const accessToken = ScriptApp.getOAuthToken();
    const response = UrlFetchApp.fetch(url, {
      method: 'delete',
      muteHttpExceptions: true,
      headers: {
        Authorization: `Bearer ${accessToken}`,
      },
    });
    return response.getResponseCode();
  }

  moveImage(
    accountId: string,
    adGroupId: string,
    fileName: string,
    fromDir: string,
    toDir: string
  ) {
    const fromObject = encodeURIComponent(
      `${accountId}/${adGroupId}/${fromDir}/${fileName}`
    );
    const toObject = encodeURIComponent(
      `${accountId}/${adGroupId}/${toDir}/${fileName}`
    );
    const url = `${this._BASE_PATH}/storage/v1/b/${this._bucket}/o/${fromObject}/rewriteTo/b/${this._bucket}/o/${toObject}`;
    const accessToken = ScriptApp.getOAuthToken();

    const response = UrlFetchApp.fetch(url, {
      method: 'post',
      muteHttpExceptions: true,
      headers: {
        Authorization: `Bearer ${accessToken}`,
      },
    });
    if (response.getResponseCode() === 200) {
      return this._deleteImage(accountId, adGroupId, fromDir, fileName);
    }
  }

  moveImages(
    accountId: string,
    adGroupId: string,
    images: GoogleCloud.Storage.Image[],
    fromDir: string,
    toDir: string
  ) {
    for (const image of images) {
      this.moveImage(accountId, adGroupId, image.name, fromDir, toDir);
    }
  }

  _copyImage(fromFile: string, toFile: string) {
    const fromObject = encodeURIComponent(fromFile);
    const toObject = encodeURIComponent(toFile);
    const url = `${this._BASE_PATH}/storage/v1/b/${this._bucket}/o/${fromObject}/rewriteTo/b/${this._bucket}/o/${toObject}`;
    const accessToken = ScriptApp.getOAuthToken();

    const response = UrlFetchApp.fetch(url, {
      method: 'post',
      muteHttpExceptions: true,
      headers: {
        Authorization: `Bearer ${accessToken}`,
      },
    });

    return response.getResponseCode();
  }

  copyAllImages(
    fromAccountId: string,
    fromAdGroupId: string,
    fromDirs: string[],
    toAccountId: string,
    toAdGroupId: string,
    toDir: string
  ) {
    Logger.log(
      `Starting copying the files FROM account "${fromAccountId}" ad group "${fromAdGroupId}" TO account "${toAccountId}" ad group "${toAdGroupId}"`
    );
    const images = this.listImages(fromAccountId, fromAdGroupId, fromDirs);
    if (!images?.items?.length) {
      Logger.log('Empty files list, nothing to copy');
      return;
    }

    for (const image of images.items) {
      const newFileName = image.name.split('/').slice(-1)[0];

      const toFile = `${toAccountId}/${toAdGroupId}/${toDir}/${newFileName}`;
      Logger.log(`Copying from "${image.name}" to "${toFile}"`);
      this._copyImage(image.name, toFile);
    }
  }
}

```

### File: src\gemini-validation-service.ts
```ts
/**
 * Copyright 2023 Google LLC
 *
 * Licensed under the Apache License, Version 2.0 (the "License");
 * you may not use this file except in compliance with the License.
 * You may obtain a copy of the License at
 *
 *       http://www.apache.org/licenses/LICENSE-2.0
 *
 * Unless required by applicable law or agreed to in writing, software
 * distributed under the License is distributed on an "AS IS" BASIS,
 * WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
 * See the License for the specific language governing permissions and
 * limitations under the License.
 */
import { CONFIG } from './config';
import { GcsApi } from './gcs-api';
import { VertexAiApi } from './vertex-ai-api';
import { GoogleAdsApiFactory } from './google-ads-api-mock';

export const POLICY_VIOLATIONS_FILE = 'policyViolations.json';

export interface PolicyViolation {
  policy: string;
  reasoning: string;
}

export interface ImagePolicyViolations {
  image: string;
  violations: PolicyViolation[];
}

export class GeminiValidationService {
  private readonly _gcsApi;
  private readonly _googleAdsApi;
  private readonly _vertexAiApi;

  private readonly sheetName = 'Policies';

  constructor() {
    this._gcsApi = new GcsApi(CONFIG['GCS Bucket']);
    this._vertexAiApi = new VertexAiApi(
      'us-central1-aiplatform.googleapis.com',
      CONFIG['GCP Project']!
    );
    this._googleAdsApi = GoogleAdsApiFactory.createObject();
  }

  getPrompt() {
    if (!CONFIG['Image Validation Prompt']) {
      throw 'Config variable "Image Validation Prompt" should not be empty';
    }

    return CONFIG['Image Validation Prompt'];
  }

  getPolicies() {
    const error = `Error: No policies are found. 
      Please write the policies in the sheet "${this.sheetName}". 
      Remember, the first row is always header.`;

    const sheet = SpreadsheetApp.getActiveSpreadsheet().getSheetByName(
      this.sheetName
    );
    if (!sheet) {
      throw error;
    }

    const sheetData = sheet.getDataRange().getValues();
    if (!sheetData) {
      throw error;
    }

    return sheetData
      .map(x => x[0]) // Only the first column contains the policy text
      .slice(1) // Removing the header
      .join('\n');
  }

  run() {
    const prompt = this.getPrompt().replaceAll(
      '<policies>',
      this.getPolicies()
    );

    const adGroups = this._googleAdsApi.getAdGroups();
    for (const adGroup of adGroups) {
      Logger.log(
        `Processing Ad Group ${adGroup.adGroup.name} (${adGroup.adGroup.id})...`
      );

      const images = this._gcsApi.getImages(
        GoogleAdsApiFactory.getAdsAccountId(),
        adGroup.adGroup.id,
        [CONFIG['Generated DIR']]
      );

      if (images.length === 0) {
        Logger.log('No images to validate.');
      } else {
        const violationsPerImage: ImagePolicyViolations[] = [];
        images.forEach(image => {
          const gcsPath = `gs://${CONFIG['GCS Bucket']}/${image.fullName}`;
          Logger.log(`Validating ${gcsPath}`);

          const validationResult = this._vertexAiApi.callGeminiApi(
            prompt,
            gcsPath
          );

          Logger.log('Response from Gemini:');
          Logger.log(validationResult);

          if (validationResult) {
            const json = this.textToJSON(validationResult);
            if (json.length) {
              violationsPerImage.push({
                image: image.name,
                violations: json,
              });
            }
          }
        });

        if (violationsPerImage.length) {
          const jsonPath = `${adGroup.customer.id}/${adGroup.adGroup.id}/${CONFIG['Generated DIR']}/${POLICY_VIOLATIONS_FILE}`;
          Logger.log(`Saving violations on GCS: ${jsonPath}`);
          this._gcsApi.uploadFile(JSON.stringify(violationsPerImage), jsonPath);
        }
      }
    }

    Logger.log('Finished validating images.');
  }

  textToJSON(text: string) {
    try {
      const escapedText = text.replaceAll('```json', '').replaceAll('```', '');
      return JSON.parse(escapedText);
    } catch (e) {
      Logger.log(e);
    }

    return [];
  }
}

function runGeminiValidationService() {
  const geminiValidationService = new GeminiValidationService();
  geminiValidationService.run();
}

```

### File: src\google-ads-api-mock.ts
```ts
/**
 * Copyright 2023 Google LLC
 *
 * Licensed under the Apache License, Version 2.0 (the "License");
 * you may not use this file except in compliance with the License.
 * You may obtain a copy of the License at
 *
 *       http://www.apache.org/licenses/LICENSE-2.0
 *
 * Unless required by applicable law or agreed to in writing, software
 * distributed under the License is distributed on an "AS IS" BASIS,
 * WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
 * See the License for the specific language governing permissions and
 * limitations under the License.
 */
import { CONFIG } from './config';
import { GoogleAdsApi, GoogleAdsApiInterface } from './google-ads-api';

export class GoogleAdsApiFactory {
  static mockAccountId = 'Mock';

  static checkSheet() {
    const sheet = SpreadsheetApp.getActiveSpreadsheet().getSheetByName(
      CONFIG['Google Ads Mock Sheet']
    );
    if (!sheet) {
      throw `Mock sheet for Google Ads '${CONFIG['Google Ads Mock Sheet']}' does not exist.`;
    }
  }

  static createObject() {
    if (!CONFIG['Google Ads Mock Sheet']) {
      return new GoogleAdsApi(
        CONFIG['Ads API Key'],
        CONFIG['Manager ID'],
        CONFIG['Account ID']
      );
    }

    GoogleAdsApiFactory.checkSheet();

    Logger.log(
      `Mocking Google Ads API from the sheet '${CONFIG['Google Ads Mock Sheet']}'`
    );
    return new GoogleAdsApiMock(CONFIG['Google Ads Mock Sheet']);
  }

  static getAdsAccountId() {
    if (!CONFIG['Google Ads Mock Sheet']) {
      return CONFIG['Account ID'];
    }

    GoogleAdsApiFactory.checkSheet();

    return GoogleAdsApiFactory.mockAccountId;
  }
}

class GoogleAdsApiMock implements GoogleAdsApiInterface {
  protected data?: string[][];

  constructor(readonly sheetName: string) {
    this.data = SpreadsheetApp.getActiveSpreadsheet()
      .getSheetByName(sheetName)
      ?.getDataRange()
      .getDisplayValues()
      .slice(1); // Remove header row
  }

  getAdGroups() {
    if (!this.data) {
      return [];
    }

    return this.data.map(row => ({
      customer: { id: GoogleAdsApiFactory.mockAccountId },
      adGroup: {
        id: row[0],
        name: row[0],
      },
    }));
  }

  getKeywordsForAdGroup(id: string) {
    if (!this.data) {
      return [];
    }

    return this.data
      .filter(row => row[0] === id)
      .map(row => ({
        adGroupCriterion: {
          keyword: {
            text: row[1],
          },
        },
      }));
  }
}

```

### File: src\google-ads-api.ts
```ts
/**
 * Copyright 2023 Google LLC
 *
 * Licensed under the Apache License, Version 2.0 (the "License");
 * you may not use this file except in compliance with the License.
 * You may obtain a copy of the License at
 *
 *       http://www.apache.org/licenses/LICENSE-2.0
 *
 * Unless required by applicable law or agreed to in writing, software
 * distributed under the License is distributed on an "AS IS" BASIS,
 * WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
 * See the License for the specific language governing permissions and
 * limitations under the License.
 */
import { CONFIG } from './config';

export abstract class GoogleAdsApiInterface {
  abstract getAdGroups(): any[];
  abstract getKeywordsForAdGroup(id: string): any[];
}

export class GoogleAdsApi implements GoogleAdsApiInterface {
  private readonly _developerToken: string;
  private readonly _managerId: string;
  private readonly _customerId: string;
  private readonly _commonOptions: GoogleAds.Request;
  private readonly _basePath: string;

  constructor(developerToken: string, managerId: string, customerId: string) {
    this._developerToken = developerToken;
    this._managerId = managerId;
    this._customerId = customerId;
    this._commonOptions = {
      contentType: 'application/json',
      muteHttpExceptions: true,
      headers: {
        'Authorization': 'Bearer ' + ScriptApp.getOAuthToken(),
        'developer-token': this._developerToken,
        'login-customer-id': this._managerId,
      },
    };
    this._basePath =
      'https://googleads.googleapis.com/v20/customers/' + this._customerId;
  }

  _getResult(httpResponse: GoogleAppsScript.URL_Fetch.HTTPResponse) {
    if (httpResponse.toString().startsWith('<!DOCTYPE html>')) {
      Logger.log('Unknown API error');
      return {};
    }
    return JSON.parse(httpResponse.getContentText('UTF-8'));
  }

  _buildUrl(url: string, params: any) {
    const paramString = Object.keys(params)
      .map(key => {
        return encodeURIComponent(key) + '=' + encodeURIComponent(params[key]);
      })
      .join('&');
    return url + (url.indexOf('?') >= 0 ? '&' : '?') + paramString;
  }

  get(path: string, parameters: any) {
    const options = this._commonOptions;
    const url = this._buildUrl(this._basePath + path, parameters);
    options.method = 'get';
    return this._getResult(UrlFetchApp.fetch(url, options));
  }

  post(path: string, request: any, nextPageToken?: string) {
    const options = this._commonOptions;
    options.method = 'post';
    options.payload = JSON.stringify(request);
    if (nextPageToken) {
      options.pageToken = nextPageToken;
    }
    return this._getResult(UrlFetchApp.fetch(this._basePath + path, options));
  }

  executeSearch(query: string) {
    let nextPageToken: string | undefined = undefined;
    let results: any[] = [];
    const request = {
      query,
    };
    do {
      const result = this.post('/googleAds:search', request, nextPageToken);
      if (result.error !== undefined) {
        throw new Error(JSON.stringify(result.error));
      } else if (result.results === undefined) {
        result.results = [];
      }
      results = results.concat(result.results);
      nextPageToken = result.nextPageToken;
    } while (nextPageToken);
    return results;
  }

  getAdGroups() {
    return this.executeSearch(GoogleAdsApi.QUERIES.ADGROUPS);
  }

  uploadImageAssets(files: GoogleCloud.Storage.Image[]) {
    Logger.log(`Uploading ${files.length} images...`);
    const operations = files.map(e => {
      return GoogleAdsApi.getCreateImageOperation(null, e.name, e.content);
    });
    this._executeMutateOperations(operations);
  }

  createAdGroupAssets(
    adGroup: string,
    imageAssets: GoogleAds.Entities.Asset[]
  ) {
    const operations = imageAssets.map(e => ({
      create: {
        ad_group: adGroup,
        asset: e.resourceName,
        field_type: 'AD_IMAGE',
      },
    }));

    return this.post('/adGroupAssets:mutate', {
      customer_id: this._customerId,
      operations,
    });
  }

  deleteAdGroupAssets(resourceNames: string[]) {
    const operations = resourceNames.map(e => ({
      remove: e,
    }));

    return this.post('/adGroupAssets:mutate', {
      customer_id: this._customerId,
      operations,
    });
  }

  deleteExtensionFeedItem(resourceName?: string) {
    if (!resourceName) {
      return;
    }
    return this.post('/extensionFeedItems:mutate', {
      operations: [
        {
          remove: resourceName,
        },
      ],
    });
  }

  createAdGroupExtensionSetting(
    adGroupId: string,
    extensionFeedItems: string[]
  ) {
    return this.post('/adGroupExtensionSettings:mutate', {
      operations: [
        {
          create: {
            extensionType: 'IMAGE',
            extensionFeedItems,
            adGroup: `customers/${this._customerId}/adGroups/${adGroupId}`,
          },
        },
      ],
    });
  }

  updateAdGroupExtensionSetting(
    resourceName: string,
    extensionFeedItems: string[]
  ) {
    return this.post('/adGroupExtensionSettings:mutate', {
      operations: [
        {
          updateMask: 'extensionFeedItems',
          update: {
            resourceName,
            extensionFeedItems,
          },
        },
      ],
    });
  }

  getAssetsForAdGroup(adGroupId: string) {
    const adGroupAssets = this.getAdGroupAssetsForAdGroup(adGroupId).reduce(
      (acc, e) => ({
        ...acc,
        [e.adGroupAsset.asset]: e.adGroupAsset.resourceName,
      }),
      {}
    );

    const assets = this.executeSearch(
      GoogleAdsApi.QUERIES.ASSETS + ` AND asset.name LIKE '${adGroupId}|%'`
    ).map(e => ({
      name: e.asset.name,
      resourceName: e.asset.resourceName,
      adGroupAssetResourceName: adGroupAssets[e.asset.resourceName],
    }));

    return assets;
  }

  /**
   * Executes the given operations on the API, synchronously.
   *
   * @param {Array.<Object>} operations
   * @return {Object}
   */
  _executeMutateOperations(operations: Object[]): object {
    return this.post('/googleAds:mutate', { mutateOperations: operations });
  }

  /**
   * Yields an API operation to create an image asset.
   *
   * @param {string} [resourceName]
   * @param {string} fileName
   * @param {Array.<Byte>} fileBytes
   * @return {Object}
   */
  static getCreateImageOperation(
    resourceName: string | null,
    fileName: string,
    fileBytes: Array<number>
  ): object {
    const operation: GoogleAds.Operations.Asset = {
      assetOperation: {
        create: {
          type: 'IMAGE',
          name: fileName,
          imageAsset: { data: Utilities.base64Encode(fileBytes) },
        },
      },
    };
    if (resourceName) {
      operation.assetOperation.create.resourceName = resourceName;
    }
    return operation;
  }

  static get QUERIES() {
    return {
      SEARCH_ADS: `
        SELECT
          ad_group_ad.ad.final_urls,
          ad_group_ad.ad.responsive_search_ad.headlines,
          ad_group_ad.ad.responsive_search_ad.descriptions,
          ad_group_ad.status,
          ad_group.name,
          ad_group.resource_name
        FROM
          ad_group_ad
        WHERE
          ad_group_ad.ad.type = RESPONSIVE_SEARCH_AD
          AND ad_group_ad.status != REMOVED
        `,
      FEED_ITEMS: `
        SELECT
          extension_feed_item.image_feed_item.image_asset,
          extension_feed_item.resource_name,
          extension_feed_item.status,
          extension_feed_item.targeted_campaign,
          extension_feed_item.targeted_ad_group,
          metrics.ctr,
          metrics.impressions
        FROM
          extension_feed_item
        WHERE
          extension_feed_item.extension_type = 'IMAGE'
          AND extension_feed_item.status != 'REMOVED'
      `,
      AD_GROUP_ASSETS_FOR_CAMPAIGN_ID: `
        SELECT
          ad_group_asset.resource_name,
          campaign.id
        FROM
          ad_group_asset
        WHERE
          ad_group_asset.field_type = 'AD_IMAGE'
          AND ad_group_asset.primary_status != 'REMOVED'
          AND campaign.id = <campaign_id>

        PARAMETERS include_drafts=true
      `,
      AD_GROUP_ASSETS_FOR_AD_GROUP_ID: `
        SELECT
          ad_group.id,
          ad_group_asset.resource_name,
          ad_group_asset.asset,
          asset.name
        FROM
          ad_group_asset
        WHERE
          ad_group_asset.field_type = 'AD_IMAGE'
          AND ad_group_asset.primary_status != 'REMOVED'
          AND ad_group.id = <ad_group_id>
          AND asset.name LIKE '<ad_group_id>|%'
      `,
      ALL_AD_GROUP_ASSETS_FOR_AD_GROUP_ID: `
        SELECT
          ad_group.id,
          ad_group_asset.resource_name,
          ad_group_asset.asset,
          asset.name
        FROM
          ad_group_asset
        WHERE
          ad_group_asset.field_type = 'AD_IMAGE'
          AND ad_group_asset.primary_status != 'REMOVED'
          AND ad_group.id = <ad_group_id>
      `,
      ASSETS: `
        SELECT asset.resource_name, asset.name FROM asset WHERE asset.type = 'IMAGE'
      `,
      ADGROUPS: `
        SELECT ad_group.name, ad_group.id, customer.id FROM ad_group  WHERE campaign.id IN (${CONFIG['Campaign IDs']}) AND ad_group.status = 'ENABLED'
      `,
      ADGROUP_EXTENSION_SETTINGS: `
        SELECT ad_group_extension_setting.resource_name, ad_group_extension_setting.extension_feed_items, ad_group.id FROM ad_group_extension_setting WHERE ad_group_extension_setting.extension_type = 'IMAGE'
      `,
      EXPERIMENT_ARMS: `
        SELECT experiment_arm.campaigns FROM experiment_arm WHERE experiment.status = 'ENABLED'
      `,
      KEYWORDS_FOR_ADGROUP_ID: `
        SELECT
          ad_group_criterion.keyword.text
        FROM ad_group_criterion
        WHERE ad_group.id = <ad_group_id>
        AND ad_group_criterion.status = 'ENABLED'
        AND ad_group_criterion.negative = FALSE
        LIMIT 1000
      `,
    };
  }

  /**
   * Returns a list of campaigns for which experiments can be created.
   *
   * @param campaignIds List of campaigns where experiments need to be created
   */
  filterOutCampaignsWithExperiments(campaignIds: string[]) {
    const campaignsWithExperiments = this.executeSearch(
      GoogleAdsApi.QUERIES.EXPERIMENT_ARMS
    )
      .map(e => e.experimentArm.campaigns)
      .reduce(
        (acc, value) =>
          acc.concat(value.map((e: string) => e.split('/').slice(-1)).flat()),
        []
      );

    return campaignIds.filter(e => !campaignsWithExperiments.includes(e));
  }

  /**
   * Creates a partial experiment (without experiment arms)
   *
   * @param campaignId Campaign ID
   */
  createExperiment(campaignId: string) {
    const experiment = {
      // Name must be unique.
      name: `Adios Experiment for campaignId ${campaignId} (timestamp:${Date.now()})`,
      type: 'SEARCH_CUSTOM',
      suffix: '[Adios Experiment]',
      status: 'SETUP',
    };

    const operationResult = this.post('/experiments:mutate', {
      operations: [{ create: experiment }],
    });

    return operationResult.results[0].resourceName;
  }

  /**
   * Creates both A and B variants (aka experiment arms) of the A/B test
   *
   * @param customerId Customer Id
   * @param campaignId Campaign Id
   * @param experiment Experiment resource name
   * @returns Result of the API call
   */
  createExperimentArms(
    customerId: string,
    campaignId: string,
    experiment: string
  ) {
    const contrtolArm = {
      experiment,
      name: 'Version A (with ad group assets)',
      control: true,
      traffic_split: 50,
      campaigns: [`customers/${customerId}/campaigns/${campaignId}`],
    };

    const testArm = {
      experiment,
      name: 'Version B (without ad group assets)',
      control: false,
      traffic_split: 50,
    };

    const operationResult = this.post('/experimentArms:mutate', {
      customer_id: customerId,
      operations: [{ create: contrtolArm }, { create: testArm }],
      // To get automatically created campaign name
      response_content_type: 'MUTABLE_RESOURCE',
    });

    return operationResult;
  }

  /**
   * The in design campaign will be converted into a real campaign.
   *
   * @param resourceName
   */
  scheduleExperiment(resourceName: string) {
    return this.post(
      `/experiments/${this._getIdFromResourceName(
        resourceName
      )}:scheduleExperiment`,
      {}
    );
  }

  /**
   * Gets the last part in the the pattern XXX/YYY/ZZZ/<lastPart>
   *
   * @param resourceName
   */
  _getIdFromResourceName(resourceName: string) {
    return resourceName.split('/').slice(-1)[0];
  }

  /**
   * Returns the list of ad group level assets for the specific campaign
   *
   * @param campaignResourceName Resource name
   */
  getAdGroupAssetsForCampaign(campaignResourceName: string) {
    const campaignId = this._getIdFromResourceName(campaignResourceName);
    const query = GoogleAdsApi.QUERIES.AD_GROUP_ASSETS_FOR_CAMPAIGN_ID.replace(
      '<campaign_id>',
      campaignId
    );

    return this.executeSearch(query);
  }

  /**
   * Returns the list of Adios-managed ad group level assets for the specific
   * ad group
   *
   * @param adGroupId Ad Group ID
   */
  getAdGroupAssetsForAdGroup(adGroupId: string) {
    const query =
      GoogleAdsApi.QUERIES.AD_GROUP_ASSETS_FOR_AD_GROUP_ID.replaceAll(
        '<ad_group_id>',
        adGroupId
      );

    return this.executeSearch(query);
  }

  /**
   * Returns the list of all (including non-Adios-managed) ad group level assets
   * for the specific ad group
   *
   * @param adGroupId Ad Group ID
   */
  getAllAdGroupAssetsForAdGroup(adGroupId: string) {
    const query =
      GoogleAdsApi.QUERIES.ALL_AD_GROUP_ASSETS_FOR_AD_GROUP_ID.replaceAll(
        '<ad_group_id>',
        adGroupId
      );

    return this.executeSearch(query);
  }

  /**
   * Returns the list of keywords for the specific ad group
   *
   * @param adGroupId Ad Group ID
   */
  getKeywordsForAdGroup(adGroupId: string) {
    const query = GoogleAdsApi.QUERIES.KEYWORDS_FOR_ADGROUP_ID.replaceAll(
      '<ad_group_id>',
      adGroupId
    );

    return this.executeSearch(query);
  }

  /**
   * Remove the specified assets from the ad group
   *
   * @param assets Array of asset resourceNames
   */
  removeAssetsFromAdGroup(assets: string[]) {
    return this.post('/adGroupAssets:mutate', {
      operations: assets.map(e => ({ remove: e })),
    });
  }
}

```

### File: src\image-extension-service.ts
```ts
/**
 * Copyright 2023 Google LLC
 *
 * Licensed under the Apache License, Version 2.0 (the "License");
 * you may not use this file except in compliance with the License.
 * You may obtain a copy of the License at
 *
 *       http://www.apache.org/licenses/LICENSE-2.0
 *
 * Unless required by applicable law or agreed to in writing, software
 * distributed under the License is distributed on an "AS IS" BASIS,
 * WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
 * See the License for the specific language governing permissions and
 * limitations under the License.
 */
import { CONFIG } from './config';
import { GcsApi } from './gcs-api';
import { GoogleAdsApi } from './google-ads-api';
import { Triggerable } from './triggerable';

export class ImageExtensionService extends Triggerable {
  private readonly MAX_AD_GROUP_ASSETS = 20;

  private readonly _gcsApi;
  private readonly _googleAdsApi;

  constructor() {
    super();
    this._gcsApi = new GcsApi(CONFIG['GCS Bucket']);
    this._googleAdsApi = new GoogleAdsApi(
      CONFIG['Ads API Key'],
      CONFIG['Manager ID'],
      CONFIG['Account ID']
    );
  }

  run() {
    this.deleteTrigger();
    const adGroups = this._googleAdsApi.getAdGroups();
    const lastImageExtensionProcessedAdGroupId =
      PropertiesService.getScriptProperties().getProperty(
        'lastImageExtensionProcessedAdGroupId'
      );
    let startIndex = 0;
    if (lastImageExtensionProcessedAdGroupId) {
      const lastIndex = adGroups.findIndex(
        adGroup => adGroup.adGroup.id === lastImageExtensionProcessedAdGroupId
      );
      startIndex = Math.max(lastIndex, 0);
    }
    for (let i = startIndex; i < adGroups.length; i++) {
      const adGroup = adGroups[i];
      if (this.shouldTerminate()) {
        Logger.log(
          `The function is reaching the 6 minute timeout, and therfore will create a trigger to rerun from this ad group: ${adGroup.adGroup.name} and then self terminate.`
        );
        PropertiesService.getScriptProperties().setProperty(
          'lastImageExtensionProcessedAdGroupId',
          adGroup.adGroup.id
        );
        this.createTriggerForNextRun();
        return; // Exit the function to prevent further execution
      }
      Logger.log(
        `Processing Ad Group ${adGroup.adGroup.name} (${adGroup.adGroup.id})...`
      );
      const uploadedToGcsImages = this._gcsApi
        .listImages(CONFIG['Account ID'], adGroup.adGroup.id, [
          CONFIG['Uploaded DIR'],
        ])
        ?.items?.map(e => e.name.split('/').slice(-1)[0]);
      const notLinkedAssets = this._googleAdsApi
        .getAssetsForAdGroup(adGroup.adGroup.id)
        .filter(
          e =>
            uploadedToGcsImages?.includes(e.name) && !e.adGroupAssetResourceName
        )
        .sort((a, b) => a.name.localeCompare(b.name));
      const existingAssets = this._googleAdsApi.getAllAdGroupAssetsForAdGroup(
        adGroup.adGroup.id
      );
      notLinkedAssets.length = Math.min(
        notLinkedAssets.length,
        this.MAX_AD_GROUP_ASSETS - existingAssets.length
      );
      if (notLinkedAssets?.length > 0) {
        Logger.log(
          `Creating ${notLinkedAssets.length} ad group assets for ad group ${adGroup.adGroup.id}...`
        );
        this._googleAdsApi.createAdGroupAssets(
          adGroup.adGroup.resourceName,
          notLinkedAssets
        );
      }
      const adGroupAssetsToDelete = this._googleAdsApi
        .getAdGroupAssetsForAdGroup(adGroup.adGroup.id)
        .filter(e => !uploadedToGcsImages?.includes(e.asset.name))
        .map(e => e.adGroupAsset.resourceName);
      if (adGroupAssetsToDelete?.length > 0) {
        Logger.log(
          `Deleting ${adGroupAssetsToDelete.length} ad group assets for ad group ${adGroup.adGroup.id}...`
        );
        this._googleAdsApi.deleteAdGroupAssets(adGroupAssetsToDelete);
      }
      PropertiesService.getScriptProperties().setProperty(
        'lastImageExtensionProcessedAdGroupId',
        adGroup.adGroup.id
      );
    }
    Logger.log('Finished Extension Process.');
    //If script completes without timing out, clear the stored ad group ID and any triggers
    PropertiesService.getScriptProperties().deleteProperty(
      'lastImageExtensionProcessedAdGroupId'
    );
    this.deleteTrigger();
  }

  static triggeredRun() {
    PropertiesService.getScriptProperties().setProperty(
      `${ImageExtensionService.name}StartTime`,
      new Date().getTime().toString()
    );
    const imageExtensionService = new ImageExtensionService();
    imageExtensionService.run();
  }

  static manuallyRun() {
    PropertiesService.getScriptProperties().setProperty(
      `${ImageExtensionService.name}StartTime`,
      new Date().getTime().toString()
    );
    const lastImageExtensionProcessedAdGroupId =
      PropertiesService.getScriptProperties().getProperty(
        'lastImageExtensionProcessedAdGroupId'
      );
    if (lastImageExtensionProcessedAdGroupId) {
      PropertiesService.getScriptProperties().deleteProperty(
        'lastImageExtensionProcessedAdGroupId'
      );
      Logger.log('Cleared last processed Ad Group ID for a fresh manual run.');
    }
    const imageExtensionService = new ImageExtensionService();
    imageExtensionService.run();
  }
}

```

### File: src\image-generation-service.ts
```ts
/**
 * Copyright 2023 Google LLC
 *
 * Licensed under the Apache License, Version 2.0 (the "License");
 * you may not use this file except in compliance with the License.
 * You may obtain a copy of the License at
 *
 *       http://www.apache.org/licenses/LICENSE-2.0
 *
 * Unless required by applicable law or agreed to in writing, software
 * distributed under the License is distributed on an "AS IS" BASIS,
 * WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
 * See the License for the specific language governing permissions and
 * limitations under the License.
 */
import { ADIOS_MODES, CONFIG } from './config';
import { GcsApi } from './gcs-api';
import { GoogleAdsApiFactory } from './google-ads-api-mock';
import { Triggerable } from './triggerable';
import {
  GeminiApiCallError,
  ImageGenerationApiCallError,
  JsonParseError,
  VertexAiApi,
} from './vertex-ai-api';

export class ImageGenerationService extends Triggerable {
  private readonly _gcsApi;
  private readonly _vertexAiApi;
  private readonly _googleAdsApi;

  constructor() {
    super();
    this._gcsApi = new GcsApi(CONFIG['GCS Bucket']);
    this._vertexAiApi = new VertexAiApi(
      CONFIG['GCP Project'],
      CONFIG['GCP Region'],
      CONFIG['VertexAI Api Domain Part'],
      CONFIG['Gemini Model'],
      CONFIG['Image Generation Model']
    );
    this._googleAdsApi = GoogleAdsApiFactory.createObject();
  }

  run() {
    const MAX_TRIES = 3;
    this.deleteTrigger();
    const adGroups = this._googleAdsApi.getAdGroups();

    const lastImageGenerationProcessedAdGroupId =
      PropertiesService.getScriptProperties().getProperty(
        'lastImageGenerationProcessedAdGroupId'
      );
    let startIndex = 0;
    if (lastImageGenerationProcessedAdGroupId) {
      const lastIndex = adGroups.findIndex(
        adGroup => adGroup.adGroup.id === lastImageGenerationProcessedAdGroupId
      );
      startIndex = Math.max(lastIndex, 0); // startIndex might be -1
    }
    adGroupsLoop: for (let i = startIndex; i < adGroups.length; i++) {
      const adGroup = adGroups[i];
      if (this.shouldTerminate()) {
        Logger.log(
          `The function is reaching the 6 minute timeout, and therfore will create a trigger to rerun from this ad group: ${adGroup.adGroup.name} and then self terminate.`
        );
        PropertiesService.getScriptProperties().setProperty(
          'lastImageGenerationProcessedAdGroupId',
          adGroup.adGroup.id
        );
        this.createTriggerForNextRun();
        return; // Exit the function to prevent further execution
      }

      Logger.log(
        `Processing Ad Group ${adGroup.adGroup.name} (${adGroup.adGroup.id})...`
      );
      let generatedImages = 0;
      let numTries = 0;
      // TODO: Add logic to only generate images if < "Max. bad images"
      const existingImgCount = this._gcsApi.countImages(
        adGroup.customer.id,
        adGroup.adGroup.id,
        [
          CONFIG['Generated DIR'],
          CONFIG['Uploaded DIR'],
          CONFIG['Validated DIR'],
        ]
      );
      if (existingImgCount >= CONFIG['Number of images per Ad Group']!) {
        Logger.log(
          `Ad Group ${adGroup.adGroup.name}(${adGroup.adGroup.id}) has enough generated images, skipping...`
        );
        continue;
      }
      // Calculate how many images have to be generated for this Ad Group in the whole execution, in batches
      const adGroupImgCount =
        CONFIG['Number of images per Ad Group'] - existingImgCount;
      Logger.log(
        `Generating ${adGroupImgCount} images for ${adGroup.adGroup.name}(${adGroup.adGroup.id})...`
      );

      // Process it in batches of max VISION_API_LIMIT images (as for now, 4)
      while (generatedImages < adGroupImgCount && numTries <= MAX_TRIES) {
        const imgCount = Math.min(
          this._vertexAiApi.IMAGE_GENERATION_API_LIMIT,
          adGroupImgCount - generatedImages
        );

        let gAdsData = ''; // Kwds or AdGroup data
        let imgPrompt = ''; // Prompt that will be sent to Vision API (Imagen)

        switch (CONFIG['Adios Mode']) {
          case ADIOS_MODES.AD_GROUP: {
            const regex = new RegExp(CONFIG['Ad Group Name Regex']);
            const matchGroups = this.getRegexMatchGroups(
              adGroup.adGroup.name,
              regex
            );

            if (matchGroups) {
              gAdsData = this.createPrompt(matchGroups);
            } else {
              Logger.log(
                `No matching groups found for ${adGroup.adGroup.name} with ${regex}. Using full prompt.`
              );
              gAdsData = CONFIG['ImgGen Prompt'];
            }
            break;
          }
          case ADIOS_MODES.KEYWORDS: {
            const keywordInfo = this._googleAdsApi.getKeywordsForAdGroup(
              adGroup.adGroup.id
            );
            // Set to avoid duplicated text in keywords
            const keywordList = [
              ...new Set(
                keywordInfo
                  .map(x => x.adGroupCriterion.keyword.text)
                  .filter(x => !!x)
              ),
            ];

            if (!keywordList.length) {
              Logger.log(
                `No positive keywords: skiping AdGroup ${adGroup.adGroup.id}`
              );
              continue adGroupsLoop;
            }

            Logger.log('Positive keyword list:' + keywordList.join());
            gAdsData = keywordList.join();
            break;
          }
          default:
            // TODO: Prevent execution if Config is not correctly filled
            console.error(`Unknown mode: ${CONFIG['Adios Mode']}`);
        }

        // Keywords mode -> generate Imagen Prompt through Gemini API
        if (CONFIG['Adios Mode'] === ADIOS_MODES.AD_GROUP) {
          imgPrompt = gAdsData;
        } else {
          // Call Gemini to generate the Img Prompt
          const promptContext = CONFIG['Text Prompt Context'];
          let textPrompt = `${promptContext} ${CONFIG['Text Prompt']} ${gAdsData}`;

          if (CONFIG['Text Prompt Suffix']) {
            textPrompt += ' ' + CONFIG['Text Prompt Suffix'];
          }
          Logger.log('Prompt to generate Imagen Prompt: ' + textPrompt);
          try {
            imgPrompt = this._vertexAiApi.callGeminiApi(textPrompt);
          } catch (e) {
            if (e instanceof JsonParseError) {
              Logger.log('Gemini output is not correct JSON, retrying');
            } else if (e instanceof GeminiApiCallError) {
              Logger.log('Gemini call error, retrying');
            } else {
              throw e; // Unknown error
            }

            // retrying
            numTries++;
            continue;
          }
        }

        if (CONFIG['Prompt translations sheet']) {
          imgPrompt = this.applyTranslations(imgPrompt);
        }

        if (CONFIG['ImgGen Prompt Suffix']) {
          imgPrompt += ' ' + CONFIG['ImgGen Prompt Suffix'];
        }

        Logger.log(
          `Imagen Prompt for AdGroup ${adGroup.adGroup.name}: "${imgPrompt}"`
        );

        let images: string[] = [];
        try {
          images = this._vertexAiApi.callImageGenerationApi(
            imgPrompt,
            imgCount
          );
        } catch (e) {
          if (e instanceof ImageGenerationApiCallError) {
            Logger.log(
              'Not able to generate images, this might be because of the blocked content (see the logs)...'
            );
          } else {
            throw e; // Unknown error
          }
        }

        Logger.log(
          `Received ${images?.length || 0} images for ${adGroup.adGroup.name}(${
            adGroup.adGroup.id
          })...`
        );
        if (!images || !images.length) {
          numTries++;
          continue;
        }
        for (const image of images) {
          const filename = this.generateImageFileName(
            adGroup.adGroup.id,
            adGroup.adGroup.name
          );
          const folder = `${adGroup.customer.id}/${adGroup.adGroup.id}/${CONFIG['Generated DIR']}`;
          const imageBlob = Utilities.newBlob(
            Utilities.base64Decode(image),
            'image/png',
            filename
          );
          this._gcsApi.uploadImage(imageBlob, filename, folder);
        }

        // Update generatedImages to finish the while loop
        generatedImages += images.length;
      }
      PropertiesService.getScriptProperties().setProperty(
        'lastImageGenerationProcessedAdGroupId',
        adGroup.adGroup.id
      );
    }
    Logger.log('Finished generating.');
    PropertiesService.getScriptProperties().deleteProperty(
      'lastImageGenerationProcessedAdGroupId'
    );
    this.deleteTrigger();
  }
  /**
   * Create the image file name.
   *
   * Google Ads filenames can be up to 128 characters long. If a long ad group
   * name is provided as an argument, this will be trimmed so that the final
   * name does not exceed this.
   *
   * @param {number} adGroupId: the ID of the ad group
   * @param {string} adGroupName: the name of the ad group
   * @returns {string} a file name that's less than 128 characters long, that
   *   takes the form `adGroupId|adGroupName|timestamp`
   */
  generateImageFileName(adGroupId: number, adGroupName: string) {
    // Remove any slashes in the ad group name as that would be problematic with
    // the file path
    adGroupName = adGroupName.replaceAll('/', ''); // TODO: Escape "|"
    // Some ad group names can be very long. Trim them to stay within the 128
    // character limit.
    const fileNameLimit = 128;
    const now = Date.now().toString();
    // These are the | characters added to the final string.
    const extraChars = 2;
    const adGroupNameLimit =
      fileNameLimit - now.length - adGroupId.toString().length - extraChars;
    const trimmedAdGroupName = adGroupName.slice(0, adGroupNameLimit);
    return `${adGroupId}|${trimmedAdGroupName}|${Date.now()}`;
  }
  /**
   * For a given string & regex return the match groups if they exist else null
   */
  getRegexMatchGroups(str: string, regex: RegExp) {
    const regexMatch = str.match(regex);
    if (regexMatch !== null) {
      return regexMatch.groups;
    }
    return null;
  }
  /**
   * Inject the values from the object into the prompt and return.
   *
   * A prompt can have placeholders for keys in the object. For example:
   * "A photo of a ${city} in sharp, 4k".
   * If an object with { 'city': 'London' } is provided it will replace the
   * placeholder and return "A photo of a London in sharp, 4k".
   */
  createPrompt(obj: { [key: string]: string }) {
    let prompt = CONFIG['ImgGen Prompt'];
    for (const [key, value] of Object.entries(obj)) {
      prompt = prompt.replaceAll('${' + key + '}', value);
    }
    return prompt;
  }

  /**
   * Simple text replacer (based on the translations sheet data)
   *
   * @param prompt
   */
  applyTranslations(prompt: string) {
    const error = `Error: No translations are found.
      Please check that sheet "${CONFIG['Prompt translations sheet']}" exists
      and contains the translations. Remember, the first row is always header.`;

    const sheet = SpreadsheetApp.getActiveSpreadsheet().getSheetByName(
      CONFIG['Prompt translations sheet']
    );
    if (!sheet) {
      throw error;
    }

    const translations = sheet.getDataRange().getDisplayValues().slice(1); // Removing the header
    if (!translations) {
      throw error;
    }

    return translations.reduce((acc, t) => acc.replaceAll(t[0], t[1]), prompt);
  }

  static triggeredRun() {
    PropertiesService.getScriptProperties().setProperty(
      `${ImageGenerationService.name}StartTime`,
      new Date().getTime().toString()
    );
    const imageGenerationService = new ImageGenerationService();
    imageGenerationService.run();
  }

  static manuallyRun() {
    PropertiesService.getScriptProperties().setProperty(
      `${ImageGenerationService.name}StartTime`,
      new Date().getTime().toString()
    );
    const lastImageGenerationProcessedAdGroupId =
      PropertiesService.getScriptProperties().getProperty(
        'lastImageGenerationProcessedAdGroupId'
      );
    if (lastImageGenerationProcessedAdGroupId) {
      PropertiesService.getScriptProperties().deleteProperty(
        'lastImageGenerationProcessedAdGroupId'
      );
      Logger.log('Cleared last processed Ad Group ID for a fresh manual run.');
    }
    const imageGenerationService = new ImageGenerationService();
    imageGenerationService.run();
  }
}

```

### File: src\image-upload-service.ts
```ts
/**
 * Copyright 2023 Google LLC
 *
 * Licensed under the Apache License, Version 2.0 (the "License");
 * you may not use this file except in compliance with the License.
 * You may obtain a copy of the License at
 *
 *       http://www.apache.org/licenses/LICENSE-2.0
 *
 * Unless required by applicable law or agreed to in writing, software
 * distributed under the License is distributed on an "AS IS" BASIS,
 * WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
 * See the License for the specific language governing permissions and
 * limitations under the License.
 */
import { CONFIG } from './config';
import { GcsApi } from './gcs-api';
import { GoogleAdsApi } from './google-ads-api';
import { Triggerable } from './triggerable';

export class ImageUploadService extends Triggerable {
  private readonly _gcsApi;
  private readonly _googleAdsApi;

  constructor() {
    super();
    this._gcsApi = new GcsApi(CONFIG['GCS Bucket']);
    this._googleAdsApi = new GoogleAdsApi(
      CONFIG['Ads API Key'],
      CONFIG['Manager ID'],
      CONFIG['Account ID']
    );
  }

  run() {
    this.deleteTrigger();
    const adGroups = this._googleAdsApi.getAdGroups();
    const lastImageUploadProcessedAdGroupId =
      PropertiesService.getScriptProperties().getProperty(
        'lastImageUploadProcessedAdGroupId'
      );
    let startIndex = 0;
    if (lastImageUploadProcessedAdGroupId) {
      const lastIndex = adGroups.findIndex(
        adGroup => adGroup.adGroup.id === lastImageUploadProcessedAdGroupId
      );
      startIndex = Math.max(lastIndex, 0);
    }
    for (let i = startIndex; i < adGroups.length; i++) {
      const adGroup = adGroups[i];
      if (this.shouldTerminate()) {
        Logger.log(
          `The function is reaching the 6 minute timeout, and therfore will create a trigger to rerun from this ad group: ${adGroup.adGroup.name} and then self terminate.`
        );
        PropertiesService.getScriptProperties().setProperty(
          'lastImageUploadProcessedAdGroupId',
          adGroup.adGroup.id
        );
        this.createTriggerForNextRun();
        return; // Exit the function to prevent further execution
      }
      Logger.log(
        `Processing Ad Group ${adGroup.adGroup.name} (${adGroup.adGroup.id})...`
      );
      const imgFolder = CONFIG['Validated DIR'] || CONFIG['Generated DIR'];
      const images = this._gcsApi.getImages(
        CONFIG['Account ID'],
        adGroup.adGroup.id,
        [imgFolder]
      ) as GoogleCloud.Storage.Image[];
      // Upload new images
      if (images.length === 0) {
        Logger.log('No images to upload.');
      } else {
        this._googleAdsApi.uploadImageAssets(images);
        this._gcsApi.moveImages(
          CONFIG['Account ID'],
          adGroup.adGroup.id,
          images,
          imgFolder,
          CONFIG['Uploaded DIR']
        );
        PropertiesService.getScriptProperties().setProperty(
          'lastImageUploadProcessedAdGroupId',
          adGroup.adGroup.id
        );
      }
      // TODO: Remove assets from the Asset Library
    }
    Logger.log('Finished uploading images.');
    // If script completes without timing out, clear the stored ad group ID and any triggers
    PropertiesService.getScriptProperties().deleteProperty(
      'lastImageUploadProcessedAdGroupId'
    );
    this.deleteTrigger();
  }

  static triggeredRun() {
    PropertiesService.getScriptProperties().setProperty(
      `${ImageUploadService.name}StartTime`,
      new Date().getTime().toString()
    );
    const imageUploadService = new ImageUploadService();
    imageUploadService.run();
  }

  static manuallyRun() {
    PropertiesService.getScriptProperties().setProperty(
      `${ImageUploadService.name}StartTime`,
      new Date().getTime().toString()
    );
    const lastImageUploadProcessedAdGroupId =
      PropertiesService.getScriptProperties().getProperty(
        'lastImageUploadProcessedAdGroupId'
      );
    if (lastImageUploadProcessedAdGroupId) {
      PropertiesService.getScriptProperties().deleteProperty(
        'lastImageUploadProcessedAdGroupId'
      );
      Logger.log('Cleared last processed Ad Group ID for a fresh manual run.');
    }
    const imageUploadService = new ImageUploadService();
    imageUploadService.run();
  }
}

```

### File: src\index.ts
```ts
/**
 * Copyright 2023 Google LLC
 *
 * Licensed under the Apache License, Version 2.0 (the "License");
 * you may not use this file except in compliance with the License.
 * You may obtain a copy of the License at
 *
 *       http://www.apache.org/licenses/LICENSE-2.0
 *
 * Unless required by applicable law or agreed to in writing, software
 * distributed under the License is distributed on an "AS IS" BASIS,
 * WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
 * See the License for the specific language governing permissions and
 * limitations under the License.
 */

import { menu } from './menu';
import { ImageExtensionService } from './image-extension-service';
import { ImageGenerationService } from './image-generation-service';
import { ImageUploadService } from './image-upload-service';
import { ExperimentsService } from './experiments-service';
import { GeminiValidationService } from './gemini-validation-service';
import { FRONTEND_HELPER } from './frontend-helper';
import { uiHelper } from './ui-helper';

menu;
ImageExtensionService;
ImageGenerationService;
ImageUploadService;
ExperimentsService;
GeminiValidationService;
FRONTEND_HELPER;
uiHelper;

```

### File: src\menu.ts
```ts
/**
 * Copyright 2023 Google LLC
 *
 * Licensed under the Apache License, Version 2.0 (the "License");
 * you may not use this file except in compliance with the License.
 * You may obtain a copy of the License at
 *
 *       http://www.apache.org/licenses/LICENSE-2.0
 *
 * Unless required by applicable law or agreed to in writing, software
 * distributed under the License is distributed on an "AS IS" BASIS,
 * WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
 * See the License for the specific language governing permissions and
 * limitations under the License.
 */

import { ADIOS_MODES, ADIOS_MODE_CELL, sheet } from './config';
export const menu = null;
function onOpen() {
  const ui = SpreadsheetApp.getUi();
  ui.createMenu('Adios')
    .addSubMenu(
      ui
        .createMenu('▶️ Run')
        .addItem('Image generation', 'ImageGenerationService.manuallyRun')
        .addItem('Image upload', 'ImageUploadService.manuallyRun')
        .addItem('Image assets linking', 'ImageExtensionService.manuallyRun')
        .addItem('Create experiments', 'runExperimentsService')
        .addItem('Policy validation', 'runGeminiValidationService')
    )
    .addSubMenu(
      ui
        .createMenu('🕒 Schedule')
        .addItem('Every day', 'AdiosTriggers.scheduleForEveryDay')
    )
    .addToUi();
  // Show only the corresponding rows for the Adios Mode on page load
  toggleRows(sheet.getRange(ADIOS_MODE_CELL).getValue());
}

function onEdit(e: GoogleAppsScript.Events.SheetsOnEdit) {
  if (e.range.getA1Notation() === ADIOS_MODE_CELL) {
    const adiosMode = sheet.getRange(ADIOS_MODE_CELL).getValue();
    toggleRows(adiosMode);
  }
}
function toggleRows(adiosMode: string) {
  switch (adiosMode) {
    case ADIOS_MODES.AD_GROUP:
      // Show rows 7,8. Hide rows 9,10,11
      sheet.showRows(7, 2);
      sheet.hideRows(9, 3);
      break;
    case ADIOS_MODES.KEYWORDS:
      // Hide rows 7,8. Show rows 9,10,11
      sheet.showRows(9, 3);
      sheet.hideRows(7, 2);
      break;
    default:
      console.error(`Unknown mode: ${adiosMode}`);
  }
}

const allowedFunctions = [
  'ImageGenerationService.manuallyRun',
  'ImageUploadService.manuallyRun',
  'ImageExtensionService.manuallyRun',
];
class AdiosTriggers {
  /**
   * Adds time driven triggers.
   */
  static scheduleForEveryDay() {
    allowedFunctions.forEach(f =>
      ScriptApp.newTrigger(f).timeBased().everyDays(1).create()
    );
  }
}

```

### File: src\triggerable.ts
```ts
/**
 * Copyright 2023 Google LLC
 *
 * Licensed under the Apache License, Version 2.0 (the "License");
 * you may not use this file except in compliance with the License.
 * You may obtain a copy of the License at
 *
 *       http://www.apache.org/licenses/LICENSE-2.0
 *
 * Unless required by applicable law or agreed to in writing, software
 * distributed under the License is distributed on an "AS IS" BASIS,
 * WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
 * See the License for the specific language governing permissions and
 * limitations under the License.
 */
export abstract class Triggerable {
  className: string;
  constructor() {
    this.className = this.constructor.name;
  }
  shouldTerminate() {
    const startTime = Number(
      PropertiesService.getScriptProperties().getProperty(
        `${this.className}StartTime`
      )
    );
    const elapsedTime = (new Date().getTime() - startTime) / 1000; // Time in seconds
    const threshold = 300; // 5 minutes threshold
    return elapsedTime > threshold;
  }
  createTriggerForNextRun() {
    const trigger = ScriptApp.newTrigger(`${this.className}.triggeredRun`)
      .timeBased()
      .after(2 * 60 * 1000) // Set to 2 minutes later
      .create();
    console.log('Created a trigger for next run.');
    PropertiesService.getScriptProperties().setProperty(
      `${this.className}TriggerId`,
      trigger.getUniqueId()
    );
  }
  deleteTrigger() {
    const triggerId = PropertiesService.getScriptProperties().getProperty(
      `${this.className}TriggerId`
    );
    if (triggerId) {
      const allTriggers = ScriptApp.getProjectTriggers();
      for (const trigger of allTriggers) {
        if (trigger.getUniqueId() === triggerId) {
          ScriptApp.deleteTrigger(trigger);
          console.log('Deleted used image extension trigger.');
          break;
        }
      }
      PropertiesService.getScriptProperties().deleteProperty(
        `${this.className}TriggerId`
      ); // Clear the trigger ID property
    }
  }
}

```

### File: src\ui-helper.ts
```ts
/**
 * Copyright 2023 Google LLC
 *
 * Licensed under the Apache License, Version 2.0 (the "License");
 * you may not use this file except in compliance with the License.
 * You may obtain a copy of the License at
 *
 *       http://www.apache.org/licenses/LICENSE-2.0
 *
 * Unless required by applicable law or agreed to in writing, software
 * distributed under the License is distributed on an "AS IS" BASIS,
 * WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
 * See the License for the specific language governing permissions and
 * limitations under the License.
 */
export const uiHelper = null;
function doGet() {
  return HtmlService.createTemplateFromFile('ui').evaluate().setTitle('Adios');
}

function include(filename: string) {
  return HtmlService.createHtmlOutputFromFile(filename).getContent();
}

```

### File: src\vertex-ai-api.ts
```ts
/**
 * Copyright 2023 Google LLC
 *
 * Licensed under the Apache License, Version 2.0 (the "License");
 * you may not use this file except in compliance with the License.
 * You may obtain a copy of the License at
 *
 *       http://www.apache.org/licenses/LICENSE-2.0
 *
 * Unless required by applicable law or agreed to in writing, software
 * distributed under the License is distributed on an "AS IS" BASIS,
 * WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
 * See the License for the specific language governing permissions and
 * limitations under the License.
 */

interface VisionApiResponse {
  predictions: [
    {
      bytesBase64Encoded: string;
    }
  ];
}

interface GeminiRequest {
  text?: string;
  inlineData?: {
    image: string;
    mimeType: string;
  };
  fileData?: {
    fileUri: string;
    mimeType: string;
  };
}
/**
 * Custom error class for Gemini API call failures.
 */
export class GeminiApiCallError extends Error {}
/**
 * Custom error class for image generation API call failures.
 */
export class ImageGenerationApiCallError extends Error {}
/**
 * Custom error class for JSON parsing errors.
 */
export class JsonParseError extends Error {}
/**
 * Main interface for the VertexAI api
 */
export class VertexAiApi {
  /**
   * Default options for UrlFetchApp.fetch(...) with the auth token
   */
  private readonly _baseOptions: GoogleAppsScript.URL_Fetch.URLFetchRequestOptions =
    {
      method: 'post',
      contentType: 'application/json',
      muteHttpExceptions: true,
      headers: {
        Authorization: 'Bearer ' + ScriptApp.getOAuthToken(),
      },
    };
  /**
   * Limit on the image generation api side
   */
  readonly IMAGE_GENERATION_API_LIMIT = 4;
  /**
   * Creates a new client for interacting with Google Cloud's Vertex AI models.
   *
   * @constructor
   *
   * @param {string} _projectId - Your Google Cloud Project ID. This is required.
   * @param {string} [_region='us-central1'] - The region where your AI resources are located (e.g., 'us-central1', 'europe-west4'). Defaults to 'us-central1'.
   * @param {string} [_apiEndpoint='aiplatform.googleapis.com'] - The base API endpoint for Gemini. Usually, you won't need to change this.
   * @param {string} [_geminiModel='gemini-1.5-flash'] - The specific Gemini model for text generation tasks (e.g., 'gemini-1.5-flash'). Defaults to the latest flash model.
   * @param {string} [_imageGenerationModel='imagegeneration'] - The model for image generation tasks.
   */
  constructor(
    private _projectId: string,
    private _region = 'us-central1',
    private _apiEndpoint = 'aiplatform.googleapis.com',
    private _geminiModel = 'gemini-1.5-flash',
    private _imageGenerationModel = 'imagegeneration'
  ) {}
  /**
   * Constructs the API endpoint URL for the specified Gemini model.
   *
   * @protected
   * @param {string} model - The name of the Gen AI model (e.g., 'gemini-1.5-flash', 'imagegeneration').
   * @param {string} suffix - The model suffix. Can be found in the end point after ':' (e.g., 'generateContent', 'predict').
   * @returns {string} The complete API endpoint URL for making requests to the model.
   */
  protected getEndPoint(model: string, suffix: string) {
    return (
      `https://${this._region}-${this._apiEndpoint}/v1/projects/` +
      `${this._projectId}/locations/${this._region}/publishers/google/models/` +
      model +
      `:${suffix}`
    );
  }
  /**
   * Returns the specific API endpoint URL for the Gemini text model.
   *
   * @returns The Gemini API endpoint URL.
   * @protected
   */
  protected getGeminiEndPoint() {
    return this.getEndPoint(this._geminiModel, 'generateContent');
  }
  /**
   * Returns the specific API endpoint URL for the Vertex AI image generation model.
   *
   * @returns The image generation API endpoint URL.
   * @protected
   */
  protected getImageGenerationEndPoint() {
    return this.getEndPoint(this._imageGenerationModel, 'predict');
  }
  /**
   * Calls the Google Cloud Vertex AI API to generate images based on a text prompt.
   *
   * @param {string} prompt - The text prompt describing the desired image.
   * @param {number} [sampleCount=4] - (Optional) The number of image samples to generate. Defaults to 4.
   *
   * @returns {string[]} An array of base64-encoded image strings.
   *
   * @throws {ImageGenerationApiCallError} If the API call fails due to network issues, invalid credentials, or other errors.
   * @throws {JsonParseError} If there's an error parsing the JSON response from the Vision API.
   */
  callImageGenerationApi(prompt: string, sampleCount = 4) {
    const options = Object.assign({}, this._baseOptions);
    const payload = {
      instances: [{ prompt }],
      parameters: {
        sampleCount,
      },
    };
    options.payload = JSON.stringify(payload);
    const result = UrlFetchApp.fetch(
      this.getImageGenerationEndPoint(),
      options
    );
    if (200 !== result.getResponseCode()) {
      console.error(
        'Call to image generation API failed',
        result.getAllHeaders(),
        result.getContentText()
      );
      throw new ImageGenerationApiCallError(result.getContentText());
    }

    const resultParsed: VisionApiResponse = JSON.parse(
      result.getContentText('UTF-8')
    );
    return resultParsed.predictions?.map(e => e.bytesBase64Encoded);
  }
  /**
   * Calls the Gemini API to generate text responses, optionally using an image as context.
   *
   * @param {string} text - The text prompt to send to the Gemini model.
   * @param {string} [fileUri=''] - (Optional) A Google Cloud Storage URI (`gs://...`) to an image file for visual context.
   * @param {string} [image=''] - (Optional) Inline image data (base64 encoded) for visual context.  Use `fileUri` if possible for larger images.
   *
   * @returns {string} Generated text response from the Gemini model.
   *
   * @throws {GeminiApiCallError} If the API call fails due to network issues, invalid credentials, or other errors.
   * @throws {JsonParseError} If there's an error parsing the JSON response from the Gemini API.
   *
   * @remarks
   * Note: Only one of `fileUri` or `image` should be provided. If both are provided, `image` will be ignored.
   */
  callGeminiApi(text: string, fileUri = '', image = '') {
    const options = Object.assign({}, this._baseOptions);

    const mimeType = 'image/png';
    const parts: GeminiRequest[] = [{ text }];
    if (image) {
      parts.push({
        inlineData: { image, mimeType },
      });
    } else if (fileUri) {
      parts.push({
        fileData: { fileUri, mimeType },
      });
    }

    const payload = {
      contents: {
        role: 'user',
        parts: parts,
      },
      safety_settings: {
        category: 'HARM_CATEGORY_SEXUALLY_EXPLICIT',
        threshold: 'BLOCK_LOW_AND_ABOVE',
      },
      generation_config: {
        temperature: 0.4,
        topP: 1,
        topK: 10,
        maxOutputTokens: 2048,
      },
    };
    options.payload = JSON.stringify(payload);
    const result = UrlFetchApp.fetch(this.getGeminiEndPoint(), options);
    if (200 !== result.getResponseCode()) {
      console.error(
        'Call to Gemini API failed',
        result.getAllHeaders(),
        result.getContentText()
      );
      throw new GeminiApiCallError(result.getContentText());
    }

    let resultParsed: any;
    try {
      resultParsed = JSON.parse(result.getContentText('UTF-8'));
    } catch (e) {
      console.error(
        'JSON parse error for Gemini output',
        result.getContentText('UTF-8'),
        e
      );
      throw new JsonParseError(result.getContentText('UTF-8'));
    }

    const geminiResponse = resultParsed.candidates
      .map((candidate: any) =>
        candidate?.content?.parts?.map((part: any) => part?.text).join('')
      )
      .join('');
    return geminiResponse;
  }
}

```

### File: src\types\cloud-storage\index.d.ts
```ts
/**
 * Copyright 2023 Google LLC
 *
 * Licensed under the Apache License, Version 2.0 (the "License");
 * you may not use this file except in compliance with the License.
 * You may obtain a copy of the License at
 *
 *       http://www.apache.org/licenses/LICENSE-2.0
 *
 * Unless required by applicable law or agreed to in writing, software
 * distributed under the License is distributed on an "AS IS" BASIS,
 * WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
 * See the License for the specific language governing permissions and
 * limitations under the License.
 */
declare namespace GoogleCloud {
  namespace Storage {
    interface ListResponse {
      kind: string;
      nextPageToken: string;
      prefixes: string[];
      items: Objects[];
    }

    interface Image {
      name: string;
      fullName: string;
      content: number[];
    }

    interface Objects {
      kind: string;
      id: string;
      selfLink: string;
      mediaLink: string;
      name: string;
      bucket: string;
      generation: number;
      metageneration: number;
      contentType: string;
      storageClass: string;
      size: number;
      md5Hash: string;
      contentEncoding: string;
      contentDisposition: string;
      contentLanguage: string;
      cacheControl: string;
      crc32c: string;
      componentCount: integer;
      etag: string;
      kmsKeyName: string;
      temporaryHold: boolean;
      eventBasedHold: boolean;
      retentionExpirationTime: string;
      timeCreated: string;
      updated: string;
      timeDeleted: string;
      timeStorageClassUpdated: string;
      customTime: string;
      metadata: {
        (key: string): string;
      };
      owner: {
        entity: string;
        entityId: string;
      };
    }
  }
}

```

### File: src\types\google-ads\index.d.ts
```ts
/**
 * Copyright 2023 Google LLC
 *
 * Licensed under the Apache License, Version 2.0 (the "License");
 * you may not use this file except in compliance with the License.
 * You may obtain a copy of the License at
 *
 *       http://www.apache.org/licenses/LICENSE-2.0
 *
 * Unless required by applicable law or agreed to in writing, software
 * distributed under the License is distributed on an "AS IS" BASIS,
 * WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
 * See the License for the specific language governing permissions and
 * limitations under the License.
 */
declare namespace GoogleAds {
  interface Request extends GoogleAppsScript.URL_Fetch.URLFetchRequestOptions {
    pageToken?: string;
  }

  namespace Entities {
    interface Asset {
      name: string;
      resourceName: string;
      feedItemResourceName?: string;
    }
  }

  namespace Operations {
    interface Asset {
      assetOperation: {
        create: {
          type: string;
          name: string;
          imageAsset: { data: string };
          resourceName?: string;
        };
      };
    }
  }
}

```

### File: src\ui\.gitignore
```gitignore
# See http://help.github.com/ignore-files/ for more about ignoring files.

# Compiled output
/dist
/tmp
/out-tsc
/bazel-out

# Node
/node_modules
npm-debug.log
yarn-error.log

# IDEs and editors
.idea/
.project
.classpath
.c9/
*.launch
.settings/
*.sublime-workspace

# Visual Studio Code
.vscode/*
!.vscode/settings.json
!.vscode/tasks.json
!.vscode/launch.json
!.vscode/extensions.json
.history/*

# Miscellaneous
/.angular/cache
.sass-cache/
/connect.lock
/coverage
/libpeerconnection.log
testem.log
/typings

# System files
.DS_Store
Thumbs.db

```

### File: src\ui\angular.json
```json
{
  "$schema": "./node_modules/@angular/cli/lib/config/schema.json",
  "version": 1,
  "newProjectRoot": "projects",
  "projects": {
    "ui": {
      "projectType": "application",
      "schematics": {
        "@schematics/angular:component": {
          "standalone": true
        },
        "@schematics/angular:directive": {
          "standalone": true
        },
        "@schematics/angular:pipe": {
          "standalone": true
        }
      },
      "root": "",
      "sourceRoot": "src",
      "prefix": "app",
      "architect": {
        "build": {
          "builder": "@angular-devkit/build-angular:browser",
          "options": {
            "outputPath": "dist/ui",
            "index": "src/index.html",
            "main": "src/main.ts",
            "polyfills": [
              "zone.js"
            ],
            "tsConfig": "tsconfig.app.json",
            "assets": [
              "src/favicon.ico",
              "src/assets"
            ],
            "styles": [
              "@angular/material/prebuilt-themes/indigo-pink.css",
              "src/styles.css"
            ],
            "scripts": []
          },
          "configurations": {
            "production": {
              "budgets": [
                {
                  "type": "initial",
                  "maximumWarning": "500kb",
                  "maximumError": "1mb"
                },
                {
                  "type": "anyComponentStyle",
                  "maximumWarning": "2kb",
                  "maximumError": "4kb"
                }
              ],
              "outputHashing": "all"
            },
            "development": {
              "buildOptimizer": false,
              "optimization": false,
              "vendorChunk": true,
              "extractLicenses": false,
              "sourceMap": true,
              "namedChunks": true,
              "fileReplacements": [
                {
                  "replace": "src/environments/environment.ts",
                  "with": "src/environments/environment.development.ts"
                }
              ]
            }
          },
          "defaultConfiguration": "production"
        },
        "serve": {
          "builder": "@angular-devkit/build-angular:dev-server",
          "configurations": {
            "production": {
              "browserTarget": "ui:build:production"
            },
            "development": {
              "browserTarget": "ui:build:development"
            }
          },
          "defaultConfiguration": "development"
        },
        "extract-i18n": {
          "builder": "@angular-devkit/build-angular:extract-i18n",
          "options": {
            "browserTarget": "ui:build"
          }
        },
        "test": {
          "builder": "@angular-devkit/build-angular:karma",
          "options": {
            "polyfills": [
              "zone.js",
              "zone.js/testing"
            ],
            "tsConfig": "tsconfig.spec.json",
            "assets": [
              "src/favicon.ico",
              "src/assets"
            ],
            "styles": [
              "@angular/material/prebuilt-themes/indigo-pink.css",
              "src/styles.css"
            ],
            "scripts": []
          }
        }
      }
    }
  },
  "cli": {
    "analytics": false
  }
}

```

### File: src\ui\README.md
```md
<!--
Copyright 2023 Google LLC

Licensed under the Apache License, Version 2.0 (the "License");
you may not use this file except in compliance with the License.
You may obtain a copy of the License at

      http://www.apache.org/licenses/LICENSE-2.0

Unless required by applicable law or agreed to in writing, software
distributed under the License is distributed on an "AS IS" BASIS,
WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
See the License for the specific language governing permissions and
limitations under the License.
-->
# Ui

This project was generated with [Angular CLI](https://github.com/angular/angular-cli) version 16.0.1.

## Development server

Run `ng serve` for a dev server. Navigate to `http://localhost:4200/`. The application will automatically reload if you change any of the source files.

## Code scaffolding

Run `ng generate component component-name` to generate a new component. You can also use `ng generate directive|pipe|service|class|guard|interface|enum|module`.

## Build

Run `ng build` to build the project. The build artifacts will be stored in the `dist/` directory.

## Running unit tests

Run `ng test` to execute the unit tests via [Karma](https://karma-runner.github.io).

## Running end-to-end tests

Run `ng e2e` to execute the end-to-end tests via a platform of your choice. To use this command, you need to first add a package that implements end-to-end testing capabilities.

## Further help

To get more help on the Angular CLI use `ng help` or go check out the [Angular CLI Overview and Command Reference](https://angular.io/cli) page.

```

### File: src\ui\tsconfig.app.json
```json
/* To learn more about this file see: https://angular.io/config/tsconfig. */
{
  "extends": "./tsconfig.json",
  "compilerOptions": {
    "outDir": "./out-tsc/app",
    "types": []
  },
  "files": [
    "src/main.ts"
  ],
  "include": [
    "src/**/*.d.ts"
  ]
}

```

### File: src\ui\tsconfig.json
```json
/* To learn more about this file see: https://angular.io/config/tsconfig. */
{
  "compileOnSave": false,
  "compilerOptions": {
    "baseUrl": "./",
    "outDir": "./dist/out-tsc",
    "forceConsistentCasingInFileNames": true,
    "strict": true,
    "noImplicitOverride": true,
    "noPropertyAccessFromIndexSignature": true,
    "noImplicitReturns": true,
    "noFallthroughCasesInSwitch": true,
    "sourceMap": true,
    "declaration": false,
    "downlevelIteration": true,
    "experimentalDecorators": true,
    "moduleResolution": "node",
    "importHelpers": true,
    "target": "ES2022",
    "module": "ES2022",
    "useDefineForClassFields": false,
    "lib": [
      "ES2022",
      "dom"
    ]
  },
  "angularCompilerOptions": {
    "enableI18nLegacyMessageIdFormat": false,
    "strictInjectionParameters": true,
    "strictInputAccessModifiers": true,
    "strictTemplates": true
  }
}

```

### File: src\ui\tsconfig.spec.json
```json
/* To learn more about this file see: https://angular.io/config/tsconfig. */
{
  "extends": "./tsconfig.json",
  "compilerOptions": {
    "outDir": "./out-tsc/spec",
    "types": [
      "jasmine"
    ]
  },
  "include": [
    "src/**/*.spec.ts",
    "src/**/*.d.ts"
  ]
}

```

### File: src\ui\.vscode\extensions.json
```json
{
  // For more information, visit: https://go.microsoft.com/fwlink/?linkid=827846
  "recommendations": ["angular.ng-template"]
}

```

### File: src\ui\.vscode\launch.json
```json
{
  // For more information, visit: https://go.microsoft.com/fwlink/?linkid=830387
  "version": "0.2.0",
  "configurations": [
    {
      "name": "ng serve",
      "type": "chrome",
      "request": "launch",
      "preLaunchTask": "npm: start",
      "url": "http://localhost:4200/"
    },
    {
      "name": "ng test",
      "type": "chrome",
      "request": "launch",
      "preLaunchTask": "npm: test",
      "url": "http://localhost:9876/debug.html"
    }
  ]
}

```

### File: src\ui\.vscode\tasks.json
```json
{
  // For more information, visit: https://go.microsoft.com/fwlink/?LinkId=733558
  "version": "2.0.0",
  "tasks": [
    {
      "type": "npm",
      "script": "start",
      "isBackground": true,
      "problemMatcher": {
        "owner": "typescript",
        "pattern": "$tsc",
        "background": {
          "activeOnStart": true,
          "beginsPattern": {
            "regexp": "(.*?)"
          },
          "endsPattern": {
            "regexp": "bundle generation complete"
          }
        }
      }
    },
    {
      "type": "npm",
      "script": "test",
      "isBackground": true,
      "problemMatcher": {
        "owner": "typescript",
        "pattern": "$tsc",
        "background": {
          "activeOnStart": true,
          "beginsPattern": {
            "regexp": "(.*?)"
          },
          "endsPattern": {
            "regexp": "bundle generation complete"
          }
        }
      }
    }
  ]
}

```

### File: src\ui\src\index.html
```html
<!--
Copyright 2023 Google LLC

Licensed under the Apache License, Version 2.0 (the "License");
you may not use this file except in compliance with the License.
You may obtain a copy of the License at

      http://www.apache.org/licenses/LICENSE-2.0

Unless required by applicable law or agreed to in writing, software
distributed under the License is distributed on an "AS IS" BASIS,
WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
See the License for the specific language governing permissions and
limitations under the License.
-->
<!DOCTYPE html>
<html lang="en">
  <head>
    <meta charset="utf-8" />
    <title>Ui</title>
    <base href="/" />
    <meta name="viewport" content="width=device-width, initial-scale=1" />
    <link rel="preconnect" href="https://fonts.gstatic.com" />
    <link rel="preconnect" href="https://storage.mtls.cloud.google.com" />
    <link
      href="https://fonts.googleapis.com/css2?family=Roboto:wght@300;400;500&display=swap"
      rel="stylesheet"
    />
    <link
      href="https://fonts.googleapis.com/icon?family=Material+Icons"
      rel="stylesheet"
    />
  </head>
  <body class="mat-typography" style="height: auto">
    <app-root></app-root>
  </body>
</html>

```

### File: src\ui\src\main.ts
```ts
/**
 * Copyright 2023 Google LLC
 *
 * Licensed under the Apache License, Version 2.0 (the "License");
 * you may not use this file except in compliance with the License.
 * You may obtain a copy of the License at
 *
 *       http://www.apache.org/licenses/LICENSE-2.0
 *
 * Unless required by applicable law or agreed to in writing, software
 * distributed under the License is distributed on an "AS IS" BASIS,
 * WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
 * See the License for the specific language governing permissions and
 * limitations under the License.
 */
import { bootstrapApplication } from '@angular/platform-browser';
import { appConfig } from './app/app.config';
import { AppComponent } from './app/app.component';

bootstrapApplication(AppComponent, appConfig).catch(err => console.error(err));

```

### File: src\ui\src\styles.css
```css
/*
Copyright 2023 Google LLC

Licensed under the Apache License, Version 2.0 (the "License");
you may not use this file except in compliance with the License.
You may obtain a copy of the License at

      http://www.apache.org/licenses/LICENSE-2.0

Unless required by applicable law or agreed to in writing, software
distributed under the License is distributed on an "AS IS" BASIS,
WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
See the License for the specific language governing permissions and
limitations under the License.
*/
/* You can add global styles to this file, and also import other style files */

html,
body {
  height: 100%;
}
body {
  margin: 0;
  font-family: Roboto, 'Helvetica Neue', sans-serif;
}
.mat-tooltip {
  white-space: pre-line;
  text-align-last: left;
}

```

### File: src\ui\src\app\app.component.css
```css
/*
Copyright 2023 Google LLC

Licensed under the Apache License, Version 2.0 (the "License");
you may not use this file except in compliance with the License.
You may obtain a copy of the License at

      http://www.apache.org/licenses/LICENSE-2.0

Unless required by applicable law or agreed to in writing, software
distributed under the License is distributed on an "AS IS" BASIS,
WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
See the License for the specific language governing permissions and
limitations under the License.
*/
.spacer {
  flex: 1 1 auto;
}

.ad-group-card {
  width: 80%;
  margin: auto;
  margin-bottom: 24px;
}

mat-card > mat-card-title {
  margin: 16px 0 16px 16px;
}

mat-card > mat-card-content {
  display: flex;
  flex-direction: row;
  flex-wrap: wrap;
  gap: 16px;
}

mat-paginator {
  margin-top: 24px;
  margin-right: 10%;
}

mat-toolbar {
  position: sticky;
  top: 0;
  z-index: 1000;
}

mat-slider {
  width: 150px;
}

```

### File: src\ui\src\app\app.component.html
```html
<!--
Copyright 2023 Google LLC

Licensed under the Apache License, Version 2.0 (the "License");
you may not use this file except in compliance with the License.
You may obtain a copy of the License at

      http://www.apache.org/licenses/LICENSE-2.0

Unless required by applicable law or agreed to in writing, software
distributed under the License is distributed on an "AS IS" BASIS,
WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
See the License for the specific language governing permissions and
limitations under the License.
-->
<mat-toolbar color="primary">
  <span>Adios</span>
  <span class="spacer"></span>
  <mat-slider color="accent"
    id="image-slider"
    min="1"
    max="5"
    step="1"
    (value)="imageSize"
    (change)="resizeImages($event)">
    <input matSliderThumb>
  </mat-slider>
  <button
    mat-icon-button
    matTooltip="Validate selected images"
    aria-label="Validate selected images"
    [disabled]="loading || selectedImages.length === 0"
    (click)="validateImages()"
  >
    <mat-icon>done_all</mat-icon>
  </button>
  <button
    mat-icon-button
    matTooltip="Reject selected images"
    aria-label="Reject selected images"
    [disabled]="loading || selectedImages.length === 0"
    (click)="rejectImages()"
  >
    <mat-icon>close</mat-icon>
  </button>
  <button
    mat-icon-button
    matTooltip="Reload data"
    aria-label="Reload data"
    [disabled]="loading"
    (click)="refreshData()"
  >
    <mat-icon>refresh</mat-icon>
  </button>
</mat-toolbar>
<mat-progress-bar mode="indeterminate" *ngIf="loading"></mat-progress-bar>
<mat-paginator
  #paginator
  (page)="handlePageEvent($event)"
  [disabled]="loading"
  [length]="adGroups.length"
  [pageSizeOptions]="[10, 50, 100]"
>
</mat-paginator>
<div style="margin-top: 24px" *ngIf="!loading">
  <div *ngFor="let row of data" class="ad-group-card mat-elevation-z6">
    <mat-card>
      <mat-card-title>{{ row.name }} ({{ row.id }})</mat-card-title>
      <mat-card-content>
        <image-extension
          *ngFor="let img of row.images"
          [image]="img"
          [imageSize]="imageSize"
          (click)="toggleImage(img)"
        />
      </mat-card-content>
    </mat-card>
  </div>
</div>

```

### File: src\ui\src\app\app.component.spec.ts
```ts
/**
 * Copyright 2023 Google LLC
 *
 * Licensed under the Apache License, Version 2.0 (the "License");
 * you may not use this file except in compliance with the License.
 * You may obtain a copy of the License at
 *
 *       http://www.apache.org/licenses/LICENSE-2.0
 *
 * Unless required by applicable law or agreed to in writing, software
 * distributed under the License is distributed on an "AS IS" BASIS,
 * WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
 * See the License for the specific language governing permissions and
 * limitations under the License.
 */
import { TestBed } from '@angular/core/testing';
import { AppComponent } from './app.component';

describe('AppComponent', () => {
  beforeEach(() =>
    TestBed.configureTestingModule({
      imports: [AppComponent],
    })
  );

  it('should create the app', () => {
    const fixture = TestBed.createComponent(AppComponent);
    const app = fixture.componentInstance;
    expect(app).toBeTruthy();
  });
});

```

### File: src\ui\src\app\app.component.ts
```ts
/**
 * Copyright 2023 Google LLC
 *
 * Licensed under the Apache License, Version 2.0 (the "License");
 * you may not use this file except in compliance with the License.
 * You may obtain a copy of the License at
 *
 *       http://www.apache.org/licenses/LICENSE-2.0
 *
 * Unless required by applicable law or agreed to in writing, software
 * distributed under the License is distributed on an "AS IS" BASIS,
 * WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
 * See the License for the specific language governing permissions and
 * limitations under the License.
 */
import { Component, OnInit, ViewChild } from '@angular/core';
import { CommonModule } from '@angular/common';
import { MatToolbarModule } from '@angular/material/toolbar';
import { MatButtonModule } from '@angular/material/button';
import { MatIconModule } from '@angular/material/icon';
import { MatProgressBarModule } from '@angular/material/progress-bar';
import {
  MatPaginator,
  MatPaginatorModule,
  PageEvent,
} from '@angular/material/paginator';
import { MatCardModule } from '@angular/material/card';
import { MatSliderModule } from '@angular/material/slider';
import { MatTooltipModule } from '@angular/material/tooltip';
import { ApiCallsService } from './api-calls/api-calls.service';
import { environment } from '../environments/environment';
import {
  AdGroup,
  IMAGE_STATUS,
  Image,
} from './api-calls/api-calls.service.interface';
import { ImageExtensionComponent } from './image-extension/image-extension.component';

@Component({
  selector: 'app-root',
  standalone: true,
  imports: [
    CommonModule,
    MatButtonModule,
    MatCardModule,
    MatIconModule,
    MatPaginatorModule,
    MatProgressBarModule,
    MatSliderModule,
    MatToolbarModule,
    MatTooltipModule,
    ImageExtensionComponent,
  ],
  templateUrl: './app.component.html',
  styleUrls: ['./app.component.css'],
})
export class AppComponent implements OnInit {
  @ViewChild(MatPaginator) paginator!: MatPaginator;
  env?: boolean;
  loading = false;
  adGroups: AdGroup[] = [];
  data: AdGroup[] = [];
  selectedImages: Image[] = [];
  imageSize: number = 1;

  constructor(private apiCallsService: ApiCallsService) {
    this.env = environment.production;
  }

  ngOnInit() {
    this.refreshData();
  }

  toggleImage(image: Image) {
    if (image.status !== IMAGE_STATUS.GENERATED) {
      return;
    }
    if (!image.selected) {
      this.selectedImages.push(image);
    } else {
      const index = this.selectedImages.indexOf(image);
      if (index >= 0) {
        this.selectedImages.splice(index, 1);
      }
    }
    image.selected = !image.selected;
  }

  refreshData = () => {
    this.loading = true;
    this.apiCallsService.getData().subscribe(adGroups => {
      this.adGroups = adGroups;
      this.adGroups.forEach(ag => {
        ag.images.sort((a, b) => {
          if (a.status === IMAGE_STATUS.GENERATED) {
            return -1;
          }
          if (b.status === IMAGE_STATUS.GENERATED) {
            return 1;
          }
          return 0;
        });
      });
      this.paginator?.page.emit({
        pageSize: this.paginator.pageSize,
        pageIndex: this.paginator.pageIndex,
        length: this.paginator.length,
      });
      this.loading = false;
    });
  };

  validateImages = () => {
    this.loading = true;
    this.apiCallsService
      .setImageStatus(this.selectedImages, IMAGE_STATUS.VALIDATED)
      .subscribe(() => {
        this.selectedImages = [];
        this.refreshData();
      });
  };

  rejectImages = () => {
    this.loading = true;
    this.apiCallsService
      .setImageStatus(this.selectedImages, IMAGE_STATUS.REJECTED)
      .subscribe(() => {
        this.selectedImages = [];
        this.refreshData();
      });
  };

  handlePageEvent = (e: PageEvent) => {
    this.data = this.adGroups.slice(
      e.pageIndex * e.pageSize,
      (e.pageIndex + 1) * e.pageSize
    );
  };

  resizeImages = (e: Event) => {
    this.imageSize = (e.target as HTMLInputElement).valueAsNumber;
  };
}

```

### File: src\ui\src\app\app.config.ts
```ts
/**
 * Copyright 2023 Google LLC
 *
 * Licensed under the Apache License, Version 2.0 (the "License");
 * you may not use this file except in compliance with the License.
 * You may obtain a copy of the License at
 *
 *       http://www.apache.org/licenses/LICENSE-2.0
 *
 * Unless required by applicable law or agreed to in writing, software
 * distributed under the License is distributed on an "AS IS" BASIS,
 * WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
 * See the License for the specific language governing permissions and
 * limitations under the License.
 */
import { ApplicationConfig } from '@angular/core';
import { provideAnimations } from '@angular/platform-browser/animations';
import { environment } from '../environments/environment';

export const appConfig: ApplicationConfig = {
  providers: [provideAnimations(), ...environment.providers],
};

```

### File: src\ui\src\app\api-calls\api-calls.mock.service.ts
```ts
/**
 * Copyright 2023 Google LLC
 *
 * Licensed under the Apache License, Version 2.0 (the "License");
 * you may not use this file except in compliance with the License.
 * You may obtain a copy of the License at
 *
 *       http://www.apache.org/licenses/LICENSE-2.0
 *
 * Unless required by applicable law or agreed to in writing, software
 * distributed under the License is distributed on an "AS IS" BASIS,
 * WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
 * See the License for the specific language governing permissions and
 * limitations under the License.
 */
import { Injectable, NgZone } from '@angular/core';
import {
  AdGroup,
  ApiCalls,
  IMAGE_STATUS,
  Image,
} from './api-calls.service.interface';
import { Observable } from 'rxjs';

@Injectable({
  providedIn: 'root',
})
export class ApiCallsService implements ApiCalls {
  constructor(private ngZone: NgZone) {}

  getData(): Observable<AdGroup[]> {
    return new Observable(subscriber => {
      setTimeout(() => {
        this.ngZone.run(() => {
          subscriber.next([
            {
              name: 'My Ad Group',
              id: '123',
              images: [
                {
                  filename: '20230428_11_36_13/img_5_10',
                  url: 'https://storage.mtls.cloud.google.com/adios-mvp/20230428_11_36_13/img_5_10',
                  status: IMAGE_STATUS.GENERATED,
                },
                {
                  filename: '20230428_11_36_13/img_5_8',
                  url: 'https://storage.mtls.cloud.google.com/adios-mvp/20230428_11_36_13/img_5_8',
                  status: IMAGE_STATUS.VALIDATED,
                },
                {
                  filename: '20230428_11_36_13/img_5_9',
                  url: 'https://storage.mtls.cloud.google.com/adios-mvp/20230428_11_36_13/img_5_9',
                  status: IMAGE_STATUS.GENERATED,
                },
                {
                  filename: '20230428_11_40_54/img_2_10',
                  url: 'https://storage.mtls.cloud.google.com/adios-mvp/20230428_11_40_54/img_2_10',
                  status: IMAGE_STATUS.GENERATED,
                },
                {
                  filename: '2023328111954/img_2_10',
                  url: 'https://storage.mtls.cloud.google.com/adios-mvp/2023328111954/img_2_10',
                  status: IMAGE_STATUS.VALIDATED,
                },
                {
                  filename: '2023328111954/img_2_11',
                  url: 'https://storage.mtls.cloud.google.com/adios-mvp/2023328111954/img_2_11',
                  status: IMAGE_STATUS.VALIDATED,
                },
                {
                  filename: '2023328111954/img_2_6',
                  url: 'https://storage.mtls.cloud.google.com/adios-mvp/2023328111954/img_2_6',
                  status: IMAGE_STATUS.GENERATED,
                },
                {
                  filename: '2023328112648/img_3_6',
                  url: 'https://storage.mtls.cloud.google.com/adios-mvp/2023328112648/img_3_6',
                  status: IMAGE_STATUS.GENERATED,
                },
                {
                  filename: '2023328112648/img_3_7',
                  url: 'https://storage.mtls.cloud.google.com/adios-mvp/2023328112648/img_3_7',
                  status: IMAGE_STATUS.GENERATED,
                },
                {
                  filename: '2023328113117/img_4_8',
                  url: 'https://storage.mtls.cloud.google.com/adios-mvp/2023328113117/img_4_8',
                  status: IMAGE_STATUS.GENERATED,
                },
                {
                  filename: '2023328113117/img_4_9',
                  url: 'https://storage.mtls.cloud.google.com/adios-mvp/2023328113117/img_4_9',
                  status: IMAGE_STATUS.GENERATED,
                },
              ],
            },
          ]);
          subscriber.complete();
        });
      }, 1000);
    });
  }

  setImageStatus(images: Image[], status: IMAGE_STATUS): Observable<null> {
    return new Observable(subscriber => {
      setTimeout(() => {
        this.ngZone.run(() => {
          subscriber.next();
          subscriber.complete();
        });
      }, 2000);
    });
  }
}

```

### File: src\ui\src\app\api-calls\api-calls.service.interface.ts
```ts
/**
 * Copyright 2023 Google LLC
 *
 * Licensed under the Apache License, Version 2.0 (the "License");
 * you may not use this file except in compliance with the License.
 * You may obtain a copy of the License at
 *
 *       http://www.apache.org/licenses/LICENSE-2.0
 *
 * Unless required by applicable law or agreed to in writing, software
 * distributed under the License is distributed on an "AS IS" BASIS,
 * WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
 * See the License for the specific language governing permissions and
 * limitations under the License.
 */
import { Observable } from 'rxjs';
export enum IMAGE_STATUS {
  GENERATED = 'Generated',
  VALIDATED = 'Validated',
  UPLOADED = 'Uploaded',
  DISAPPROVED = 'Disapproved',
  BAD_PERFORMANCE = 'Bad performance',
  REJECTED = 'Manually rejected',
}

export interface AdGroup {
  name: string;
  id: string;
  images: Image[];
}

export interface ImageIssue {
  message: string;
  description: string;
}

export interface Image {
  filename: string;
  url: string;
  status: IMAGE_STATUS;
  selected?: boolean;
  issues?: ImageIssue[];
}

export interface ApiCalls {
  getData(): Observable<AdGroup[]>;
  setImageStatus(images: Image[], status: IMAGE_STATUS): Observable<null>;
}

```

### File: src\ui\src\app\api-calls\api-calls.service.ts
```ts
/**
 * Copyright 2023 Google LLC
 *
 * Licensed under the Apache License, Version 2.0 (the "License");
 * you may not use this file except in compliance with the License.
 * You may obtain a copy of the License at
 *
 *       http://www.apache.org/licenses/LICENSE-2.0
 *
 * Unless required by applicable law or agreed to in writing, software
 * distributed under the License is distributed on an "AS IS" BASIS,
 * WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
 * See the License for the specific language governing permissions and
 * limitations under the License.
 */
import { Injectable, NgZone } from '@angular/core';
import {
  AdGroup,
  ApiCalls,
  IMAGE_STATUS,
  Image,
} from './api-calls.service.interface';
import { Observable } from 'rxjs';

@Injectable({
  providedIn: 'root',
})
export class ApiCallsService implements ApiCalls {
  constructor(private ngZone: NgZone) {}

  getData(): Observable<AdGroup[]> {
    return new Observable(subscriber => {
      // eslint-disable-next-line @typescript-eslint/ban-ts-comment
      // @ts-ignore
      google.script.run
        .withSuccessHandler((data: AdGroup[]) => {
          this.ngZone.run(() => {
            subscriber.next(data);
            subscriber.complete();
          });
        })
        .getData();
    });
  }

  setImageStatus(images: Image[], status: IMAGE_STATUS): Observable<null> {
    return new Observable(subscriber => {
      // eslint-disable-next-line @typescript-eslint/ban-ts-comment
      // @ts-ignore
      google.script.run
        .withSuccessHandler(() => {
          this.ngZone.run(() => {
            subscriber.next();
            subscriber.complete();
          });
        })
        .setImageStatus(images, status);
    });
  }
}

```

### File: src\ui\src\app\image-extension\image-extension.component.css
```css
/*
Copyright 2023 Google LLC

Licensed under the Apache License, Version 2.0 (the "License");
you may not use this file except in compliance with the License.
You may obtain a copy of the License at

      http://www.apache.org/licenses/LICENSE-2.0

Unless required by applicable law or agreed to in writing, software
distributed under the License is distributed on an "AS IS" BASIS,
WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
See the License for the specific language governing permissions and
limitations under the License.
*/
.selected {
  outline: 5px #3f51b5 solid;
  border-radius: 6px;
}

div {
  position: relative;
}

mat-icon {
  position: absolute;
  left: 2px;
  top: 2px;
  filter: drop-shadow(2px 2px 3px black);
}

```

### File: src\ui\src\app\image-extension\image-extension.component.html
```html
<!--
Copyright 2023 Google LLC

Licensed under the Apache License, Version 2.0 (the "License");
you may not use this file except in compliance with the License.
You may obtain a copy of the License at

      http://www.apache.org/licenses/LICENSE-2.0

Unless required by applicable law or agreed to in writing, software
distributed under the License is distributed on an "AS IS" BASIS,
WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
See the License for the specific language governing permissions and
limitations under the License.
-->
<div
  style="position: relative"
  [style.width]="getImageSize()"
  [style.height]="getImageSize()">
  <img
    ngSrc="{{ image.url }}"
    alt="{{ image.filename }}"
    fill="true"
    [class.selected]="image.selected"
    priority
  />
  <mat-icon
    matTooltip="{{ getTooltip(image) }}"
    matTooltipClass="mat-tooltip"
    [ngStyle]="getStyle(image)"
  >
    {{ getIcon(image) }}
  </mat-icon>
</div>

```

### File: src\ui\src\app\image-extension\image-extension.component.spec.ts
```ts
/**
 * Copyright 2023 Google LLC
 *
 * Licensed under the Apache License, Version 2.0 (the "License");
 * you may not use this file except in compliance with the License.
 * You may obtain a copy of the License at
 *
 *       http://www.apache.org/licenses/LICENSE-2.0
 *
 * Unless required by applicable law or agreed to in writing, software
 * distributed under the License is distributed on an "AS IS" BASIS,
 * WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
 * See the License for the specific language governing permissions and
 * limitations under the License.
 */
import { ComponentFixture, TestBed } from '@angular/core/testing';

import { ImageExtensionComponent } from './image-extension.component';

describe('ImageExtensionComponent', () => {
  let component: ImageExtensionComponent;
  let fixture: ComponentFixture<ImageExtensionComponent>;

  beforeEach(() => {
    TestBed.configureTestingModule({
      imports: [ImageExtensionComponent],
    });
    fixture = TestBed.createComponent(ImageExtensionComponent);
    component = fixture.componentInstance;
    fixture.detectChanges();
  });

  it('should create', () => {
    expect(component).toBeTruthy();
  });
});

```

### File: src\ui\src\app\image-extension\image-extension.component.ts
```ts
/**
 * Copyright 2023 Google LLC
 *
 * Licensed under the Apache License, Version 2.0 (the "License");
 * you may not use this file except in compliance with the License.
 * You may obtain a copy of the License at
 *
 *       http://www.apache.org/licenses/LICENSE-2.0
 *
 * Unless required by applicable law or agreed to in writing, software
 * distributed under the License is distributed on an "AS IS" BASIS,
 * WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
 * See the License for the specific language governing permissions and
 * limitations under the License.
 */
import { Component, Input } from '@angular/core';
import { CommonModule, NgOptimizedImage } from '@angular/common';
import { MatIconModule } from '@angular/material/icon';
import { MatTooltipModule } from '@angular/material/tooltip';
import {
  Image,
  ImageIssue,
  IMAGE_STATUS,
} from '../api-calls/api-calls.service.interface';

@Component({
  selector: 'image-extension',
  standalone: true,
  imports: [CommonModule, NgOptimizedImage, MatIconModule, MatTooltipModule],
  templateUrl: './image-extension.component.html',
  styleUrls: ['./image-extension.component.css'],
})
export class ImageExtensionComponent {
  @Input({ required: true }) image!: Image;
  @Input() imageSize: number = 1;

  getIcon = (image: Image) => {
    if (image?.issues?.length) {
      return 'error';
    }

    switch (image.status) {
      case IMAGE_STATUS.GENERATED:
        return 'pending';
      case IMAGE_STATUS.VALIDATED:
      case IMAGE_STATUS.UPLOADED:
        return 'check_circle';
      case IMAGE_STATUS.DISAPPROVED:
      case IMAGE_STATUS.BAD_PERFORMANCE:
      case IMAGE_STATUS.REJECTED:
        return 'cancel';

      default:
        return '';
    }
  };

  getStyle = (image: Image) => {
    if (image?.issues?.length) {
      return { color: '#EA4335' };
    }

    switch (image.status) {
      case IMAGE_STATUS.GENERATED:
        return { color: '#FBBC04' };
      case IMAGE_STATUS.VALIDATED:
      case IMAGE_STATUS.UPLOADED:
        return { color: '#34A853' };
      case IMAGE_STATUS.DISAPPROVED:
      case IMAGE_STATUS.BAD_PERFORMANCE:
      case IMAGE_STATUS.REJECTED:
        return { color: '#EA4335' };

      default:
        return { color: 'white' };
    }
  };

  getTooltip = (image: Image) => {
    let text = `Image: ${image.filename}
    Status: ${image.status}`;

    if (image?.issues?.length) {
      text += '\n\n' + `❗ Found (${image.issues.length}) issues:`;
      text +=
        '\n' +
        image.issues
          .map(
            issue => `⚠️ Message: "${issue.message}"
          Description: "${issue.description}"`
          )
          .join('\n------------\n');
    }

    return text;
  };

  getImageSize = () => {
    const baseSize = 128;
    return `${baseSize * this.imageSize}px`;
  };
}

```

### File: src\ui\src\assets\.gitkeep
```gitkeep

```

### File: src\ui\src\environments\environment.development.ts
```ts
/**
 * Copyright 2023 Google LLC
 *
 * Licensed under the Apache License, Version 2.0 (the "License");
 * you may not use this file except in compliance with the License.
 * You may obtain a copy of the License at
 *
 *       http://www.apache.org/licenses/LICENSE-2.0
 *
 * Unless required by applicable law or agreed to in writing, software
 * distributed under the License is distributed on an "AS IS" BASIS,
 * WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
 * See the License for the specific language governing permissions and
 * limitations under the License.
 */
import { ApiCallsService } from '../app/api-calls/api-calls.service';
import { ApiCallsService as MockApiCallsService } from '../app/api-calls/api-calls.mock.service';

export const environment = {
  production: false,
  providers: [{ provide: ApiCallsService, useExisting: MockApiCallsService }],
};

```

### File: src\ui\src\environments\environment.ts
```ts
/**
 * Copyright 2023 Google LLC
 *
 * Licensed under the Apache License, Version 2.0 (the "License");
 * you may not use this file except in compliance with the License.
 * You may obtain a copy of the License at
 *
 *       http://www.apache.org/licenses/LICENSE-2.0
 *
 * Unless required by applicable law or agreed to in writing, software
 * distributed under the License is distributed on an "AS IS" BASIS,
 * WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
 * See the License for the specific language governing permissions and
 * limitations under the License.
 */
import { ApiCallsService } from '../app/api-calls/api-calls.service';

export const environment = {
  production: true,
  providers: [{ provide: ApiCallsService }],
};

```

