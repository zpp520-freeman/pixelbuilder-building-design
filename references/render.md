# 建筑摄影精渲

## 从成品准备场景

1. 从交付存档、蓝图或已和最终文件核对过的方块数据导出。可用本机已有的世界导出工具或自编网格脚本。包内脚本只负责渲染已有场景，不含存档转换器、游戏纹理或 Blender。按目标版本取得本机合法材质。检查导出是否镜像，核对一扇窗、一段楼梯及一处非对称构件。
2. 合并外露面时保持一格一贴图，原版纹理用最近邻，立柱按轴向区分端纹与侧纹。保留半砖、楼梯、栏杆、叶片透明裁切、灯具、窗后结构。定制模型必须来自交付包且已放入场景。
3. 在 Blender 中建两台相机，命名为 Hero 和 Detail。主机位从入口或参考图确定，留出屋顶和前景空间，垂直线尽量平行。近景选能看到檐下承托、材质过渡或内透的位置。先在场景中选好画幅与像素比例，通常用 16:9、方形像素。
4. 先用天空底光照出暗面，再从侧上方加太阳光表现进深。有参考以其主光和色温为准。暮色按存档实际灯位打暖光，玻璃能同时读出反射与室内层次，避免过曝和多层过暗。保持石材中间调和屋顶纹理。保存含材质、相机、灯光和适当设备设置的 final.blend。

## 出图

在项目目录运行，按安装位置替换 blender 和脚本路径。适用于 Blender 4.5。小样只用于检查最终建筑的光照与构图，可跳过。

```sh
blender -b final.blend --python-exit-code 1 -P /path/to/pixelbuilder-building-design/scripts/render.py -- --camera Hero --shot cover --out work --draft
blender -b final.blend --python-exit-code 1 -P /path/to/pixelbuilder-building-design/scripts/render.py -- --camera Hero --shot cover --out previews
blender -b final.blend --python-exit-code 1 -P /path/to/pixelbuilder-building-design/scripts/render.py -- --camera Detail --shot detail --out previews
```

正式图使用 Cycles，默认 192 采样、长边 2560；可加 `--long-edge 3840 --samples 256`。同机位对照用 `--shot reference`。脚本关闭运动模糊和景深，使用 0.9 像素滤镜，不改源场景文件。

## 看图复核

以 100% 检查纹理是否被降噪抹糊、边缘是否锯齿、檐口是否断开，缩小检查主次和剪影。先修 UV、过滤或照明，再增加采样。几何问题回存档修复并重新导出。只有从最终方块实景生成的高清作品图才能用作封面；若用具备相近画质的客户端光影，注明实际渲染方式。
