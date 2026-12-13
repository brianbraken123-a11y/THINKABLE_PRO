import {Config} from '@remotion/cli/config';
Config.setBrowserExecutable('/usr/bin/chromium');
Config.setConcurrency(2);
Config.setCrf(17);
Config.setOverwriteOutput(true);
