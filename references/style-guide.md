# 风格一致性规范与提示词构建

## 一、风格一致性三原则

1. **主体不变**：换装/换背景时，人物五官、发型、肤色、体型须与参考图一致，不擅自改变。
2. **画风延续**：风格迁移时，笔触、色彩、光影、材质须统一到目标风格，不得混搭。
3. **色彩统一**：整体色调、明暗关系须协调，避免局部突兀。

## 二、提示词构建模板

```
[主体描述] + [目标风格] + [服装/背景要求] + [色彩/氛围] + [画质词]
```

示例：

- 风格迁移：`a young woman in white dress, watercolor painting style, soft pastel colors, high detail`
- 换装：`the same person from reference image, wearing a red evening gown, keep identical facial features and hairstyle, studio lighting, photorealistic, 8k`

## 三、通用负向词库

```
deformed, extra limbs, extra fingers, mutated hands, bad anatomy, blurry, low quality, low resolution, watermark, text, logo, jpeg artifacts, oversaturated, duplicate, cropped, ugly, malformed
```

### Meme 实体化玩法专用负向词

Meme 实体化玩法须额外排除「精致专业」倾向，保持故意业余、笨拙、廉价、荒诞：

```
cinematic lighting, shallow depth of field, professional studio, polished, glossy, luxury branding, minimal, clean flat design, 3d render, anime, softbox, rim light, beauty retouch
```

## 四、一致性校验要点

生成后逐项核对：

- 五官是否与参考图一致（换装/换背景场景）。
- 画风是否匹配目标风格（风格迁移场景）。
- 是否存在变形、多肢体、乱码文字等硬伤。
- 色彩与氛围是否符合描述。

任一不符即视为不合格，进入重试流程（最多 3 次）。

## 五、比例与尺寸约定

- 默认维持参考图宽高比。
- 常用固定比例：头像 1:1、横版封面 16:9、竖版海报 9:16、方图 1:1。
- 用户未指定时，不得擅自裁剪或拉伸主体。
