import os, json, random
from PIL import Image, ImageDraw

ID = "create_gangways"
PKG = f"src/main/java/com/filin/{ID}"

for d in [
    f"{PKG}/block",
    f"{PKG}/client",
    "src/main/resources/META-INF",
    f"src/main/resources/assets/{ID}/blockstates",
    f"src/main/resources/assets/{ID}/models/block",
    f"src/main/resources/assets/{ID}/models/item",
    f"src/main/resources/assets/{ID}/textures/block",
    f"src/main/resources/assets/{ID}/textures/item",
    f"src/main/resources/assets/{ID}/textures/gui",
    f"src/main/resources/assets/{ID}/lang",
]:
    os.makedirs(d, exist_ok=True)

def wf(p, c):
    with open(p, "w", encoding="utf-8") as f:
        f.write(c.lstrip("\n"))

wf("settings.gradle", """pluginManagement { repositories { gradlePluginPortal(); maven { url = 'https://maven.neoforged.net/releases' } } }
plugins { id 'org.gradle.toolchains.foojay-resolver-convention' version '0.8.0' }
rootProject.name = 'create_gangways'
""")

wf("gradle.properties", """org.gradle.jvmargs=-Xmx3G
org.gradle.daemon=false
minecraft_version=1.21.1
neo_version=21.1.77
mod_id=create_gangways
mod_name=Create: Gangways & Bellows
mod_version=0.2.0-beta
mod_group_id=com.filin.create_gangways
""")

wf("build.gradle", """plugins { id 'java-library'; id 'net.neoforged.moddev' version '2.0.42-beta' }
version = mod_version
group = mod_group_id
base { archivesName = mod_id }
java.toolchain.languageVersion = JavaLanguageVersion.of(21)
neoForge { version = project.neo_version; mods { "${mod_id}" { sourceSet(sourceSets.main) } } }
repositories { mavenCentral() }
tasks.withType(JavaCompile).configureEach { options.encoding = 'UTF-8' }
""")

wf("src/main/resources/META-INF/neoforge.mods.toml", """modLoader="javafml"
loaderVersion="[4,)"
license="MIT"
[[mods]]
modId="create_gangways"
version="0.2.0-beta"
displayName="Create: Gangways & Bellows"
logoFile="logo.png"
authors="Filin-ui"
description="Realistic 2.5-block train gangways, dynamic stretching bellows, 2x2x1 compressor and pneumatic air brakes for Create Simulated."
[[dependencies.create_gangways]]
modId="neoforge"
type="required"
versionRange="[21.1,)"
ordering="NONE"
side="BOTH"
[[dependencies.create_gangways]]
modId="minecraft"
type="required"
versionRange="[1.21.1,1.22)"
ordering="NONE"
side="BOTH"
""")

def tex(path, size, fn):
    img = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    fn(ImageDraw.Draw(img), img)
    img.save(path)

# Logo 64x64
def draw_logo(d, img):
    d.ellipse((3, 3, 60, 60), fill=(26, 68, 122, 255), outline=(145, 200, 255, 255), width=3)
    d.ellipse((7, 7, 56, 56), outline=(65, 125, 190, 255), width=1)
    for x in range(17, 47, 3):
        c = (38, 41, 46, 255) if (x // 3) % 2 == 0 else (68, 73, 82, 255)
        d.rectangle((x, 18, x + 2, 45), fill=c)
    d.rectangle((12, 16, 16, 47), fill=(196, 152, 68, 255), outline=(115, 84, 32, 255))
    d.rectangle((47, 16, 51, 47), fill=(196, 152, 68, 255), outline=(115, 84, 32, 255))

tex("src/main/resources/logo.png", 64, draw_logo)

# Diagonal Black Rubber Lubricant (Exact Super Glue Silhouette)
def draw_lub(d, img):
    # Tip
    img.putpixel((13, 2), (210, 215, 222, 255))
    img.putpixel((12, 2), (165, 172, 180, 255))
    img.putpixel((13, 3), (165, 172, 180, 255))
    # Brass collar
    for x, y in [(11, 3), (12, 4), (10, 4), (11, 5)]:
        img.putpixel((x, y), (205, 160, 68, 255))
    # Dark graphite body
    body = [
        (9,5),(10,6),(8,6),(9,7),(10,7),(7,7),(8,8),(9,8),(6,8),(7,9),(8,9),
        (5,9),(6,10),(7,10),(4,10),(5,11),(6,11),(3,11),(4,12),(5,12),(2,12),(3,13),(4,13)
    ]
    for x, y in body:
        img.putpixel((x, y), (30, 33, 38, 255))
    # Highlights & crimps
    for x, y in [(8,6),(7,7),(6,8),(5,9),(4,10),(3,11)]:
        img.putpixel((x, y), (56, 61, 70, 255))
    for x, y in [(2,13),(3,14),(4,14),(1,13)]:
        img.putpixel((x, y), (20, 22, 26, 255))
    # White & Blue Label
    for x, y in [(7,8),(8,8),(6,9),(7,9)]:
        img.putpixel((x, y), (235, 238, 242, 255))
    img.putpixel((6, 10), (50, 145, 225, 255))
    img.putpixel((5, 10), (50, 145, 225, 255))

tex(f"src/main/resources/assets/{ID}/textures/item/rubber_lubricant.png", 16, draw_lub)

# Create-palette textured blocks (Andesite, Brass, Rubber, Rust)
rng = random.Random(42)

def draw_bellows_tex(d, img):
    for x in range(16):
        fold = (x % 4)
        base = 34 if fold == 0 else (58 if fold == 1 else (48 if fold == 2 else 30))
        for y in range(16):
            n = rng.randint(-4, 4)
            img.putpixel((x, y), (base + n, base + 2 + n, base + 5 + n, 255))
    # Andesite end frames + rivets
    for y in range(16):
        for x in [0, 1, 14, 15]:
            c = 98 if x in [0, 15] else 74
            img.putpixel((x, y), (c, c + 4, c + 8, 255))
        if y % 4 == 1:
            img.putpixel((1, y), (145, 152, 160, 255))
            img.putpixel((14, y), (145, 152, 160, 255))

def draw_cushion_tex(d, img):
    for y in range(16):
        for x in range(16):
            edge = 14 if (x in [0, 15] or y in [0, 15]) else 0
            n = rng.randint(-3, 3)
            img.putpixel((x, y), (28 + edge + n, 30 + edge + n, 34 + edge + n, 255))

def draw_coupling_tex(d, img):
    draw_bellows_tex(d, img)
    # Create Brass heavy reinforcement frame
    for y in range(16):
        for x in [0, 1, 14, 15]:
            c = (204, 158, 66, 255) if x in [0, 15] else (154, 114, 42, 255)
            img.putpixel((x, y), c)
    for x in range(16):
        img.putpixel((x, 0), (204, 158, 66, 255))
        img.putpixel((x, 15), (154, 114, 42, 255))

def draw_metal_tex(d, img):
    for y in range(16):
        for x in range(16):
            n = rng.randint(-5, 5)
            c = 92 + n
            if x in [0, 15] or y in [0, 15]:
                c = 64
            elif x == 1 or y == 1:
                c = 126
            img.putpixel((x, y), (c, c + 4, c + 9, 255))
    for rx, ry in [(2,2),(13,2),(2,13),(13,13),(2,8),(13,8)]:
        img.putpixel((rx, ry), (160, 168, 178, 255))

def draw_rusted_tex(d, img):
    draw_metal_tex(d, img)
    for _ in range(38):
        rx, ry = rng.randint(1, 14), rng.randint(1, 14)
        img.putpixel((rx, ry), (146, 66, 26, 255))
        if rx + 1 < 15:
            img.putpixel((rx + 1, ry), (174, 86, 34, 255))

def draw_compressor_tex(d, img):
    # Brass & Iron Steampunk Compressor
    for y in range(16):
        for x in range(16):
            n = rng.randint(-4, 4)
            if x in [0, 1, 14, 15] or y in [0, 1, 14, 15]:
                img.putpixel((x, y), (188 + n, 144 + n, 58 + n, 255))
            elif y % 2 == 0:
                img.putpixel((x, y), (42 + n, 45 + n, 50 + n, 255))
            else:
                img.putpixel((x, y), (74 + n, 79 + n, 86 + n, 255))

def draw_hose_tex(accent):
    def _fn(d, img):
        for y in range(16):
            for x in range(16):
                n = rng.randint(-4, 4)
                if y < 6:
                    c = 78 + n
                    img.putpixel((x, y), (c, c + 4, c + 8, 255))
                else:
                    img.putpixel((x, y), (accent[0] + n, accent[1] + n, accent[2] + n, 255))
    return _fn

tex_fns = {
    "bellows_gangway": draw_bellows_tex,
    "rubber_cushion_gangway": draw_cushion_tex,
    "coupling_gangway": draw_coupling_tex,
    "metal_gangway": draw_metal_tex,
    "broken_rusted_gangway": draw_rusted_tex,
    "air_compressor": draw_compressor_tex,
    "hose_beam_air": draw_hose_tex((52, 138, 210)),
    "hose_beam_brake_valve": draw_hose_tex((190, 62, 44)),
    "hose_beam_brake_line": draw_hose_tex((205, 160, 52)),
}

def bx(x1, y1, z1, x2, y2, z2):
    f = {"texture": "#all"}
    return {"from": [x1, y1, z1], "to": [x2, y2, z2], "faces": {"north": f, "south": f, "east": f, "west": f, "up": f, "down": f}}

# Realistic 2.5-block tall (40px) open-walkway models, 2x2x1 (32x16x32) compressor, wide hose beams
models_3d = {
    "bellows_gangway": [
        bx(-4, 0, 0, -1, 32, 16),
        bx(17, 0, 0, 20, 32, 16),
        bx(-4, 32, 0, 20, 38, 16),
        bx(-4, 0, 0, 20, 2, 16),
    ],
    "rubber_cushion_gangway": [
        bx(-4, 0, 2, 0, 32, 14),
        bx(16, 0, 2, 20, 32, 14),
        bx(-4, 32, 2, 20, 38, 14),
        bx(-4, 0, 2, 20, 2, 14),
    ],
    "coupling_gangway": [
        bx(-6, 0, 0, -2, 32, 16),
        bx(18, 0, 0, 22, 32, 16),
        bx(-6, 32, 0, 22, 40, 16),
        bx(-6, 0, 0, 22, 2, 16),
    ],
    "metal_gangway": [
        bx(-4, 0, 3, -1, 32, 13),
        bx(17, 0, 3, 20, 32, 13),
        bx(-4, 32, 3, 20, 38, 13),
        bx(-4, 0, 0, 20, 2, 16),
    ],
    "broken_rusted_gangway": [
        bx(-4, 0, 4, -1, 22, 12),
        bx(17, 0, 5, 20, 15, 11),
        bx(-2, 0, 2, 18, 2, 14),
    ],
    "air_compressor": [
        bx(-8, 0, -8, 24, 13, 24),
        bx(-6, 13, -6, 22, 16, 22),
        bx(-4, 2, -10, 4, 10, -8),
        bx(12, 2, -10, 20, 10, -8),
    ],
    "hose_beam_air": [
        bx(-12, 10, 5, 28, 16, 11),
        bx(-4, 1, 7, -1, 10, 9),
        bx(17, 1, 7, 20, 10, 9),
        bx(6, 3, 6, 10, 10, 10),
    ],
    "hose_beam_brake_valve": [
        bx(-12, 10, 5, 28, 16, 11),
        bx(5, 0, 5, 11, 10, 11),
        bx(-6, 2, 7, -3, 10, 9),
        bx(19, 2, 7, 22, 10, 9),
    ],
    "hose_beam_brake_line": [
        bx(-12, 10, 5, 28, 16, 11),
        bx(-5, 1, 7, -2, 10, 9),
        bx(18, 1, 7, 21, 10, 9),
    ],
}

for k, fn in tex_fns.items():
    tex(f"src/main/resources/assets/{ID}/textures/block/{k}.png", 16, fn)
    wf(f"src/main/resources/assets/{ID}/blockstates/{k}.json", json.dumps({
        "variants": {
            "facing=north": {"model": f"{ID}:block/{k}"},
            "facing=south": {"model": f"{ID}:block/{k}", "y": 180},
            "facing=west": {"model": f"{ID}:block/{k}", "y": 270},
            "facing=east": {"model": f"{ID}:block/{k}", "y": 90}
        }
    }))
    wf(f"src/main/resources/assets/{ID}/models/block/{k}.json", json.dumps({
        "parent": "minecraft:block/block",
        "textures": {"all": f"{ID}:block/{k}", "particle": f"{ID}:block/{k}"},
        "elements": models_3d[k]
    }))
    wf(f"src/main/resources/assets/{ID}/models/item/{k}.json", json.dumps({"parent": f"{ID}:block/{k}"}))

wf(f"src/main/resources/assets/{ID}/models/item/rubber_lubricant.json", json.dumps({
    "parent": "minecraft:item/generated",
    "textures": {"layer0": f"{ID}:item/rubber_lubricant"}
}))

# Animated 9-slot Creative Banner (162x36 -> 2 frames of 162x18)
def draw_banner(d, img):
    for frame in range(2):
        oy = frame * 18
        d.rectangle((0, oy, 161, oy + 17), fill=(118, 188, 242, 255))
        d.rectangle((142, oy + 1, 148, oy + 6), fill=(255, 232, 85, 255))
        d.rectangle((0, oy + 13, 161, oy + 17), fill=(96, 100, 106, 255))
        d.rectangle((12, oy + 6, 14, oy + 13), fill=(102, 70, 40, 255))
        d.ellipse((7, oy + 1, 19, oy + 8), fill=(62, 142, 54, 255))
        lx = 16 + frame * 4
        ly = oy + 8 + frame * 3
        d.rectangle((lx, ly, lx + 1, ly + 1), fill=(85, 178, 64, 255))
        gap = 8 if frame == 0 else 22
        le = 78 - gap // 2
        rs = 78 + gap // 2
        d.rectangle((36, oy + 4, le, oy + 14), fill=(44, 112, 76, 255))
        d.rectangle((rs, oy + 4, 124, oy + 14), fill=(44, 112, 76, 255))
        d.rectangle((le, oy + 5, rs, oy + 13), fill=(42, 45, 52, 255))

tex(f"src/main/resources/assets/{ID}/textures/gui/creative_banner.png", 162, lambda d, i: None)
banner_img = Image.new("RGBA", (162, 36), (0, 0, 0, 0))
draw_banner(ImageDraw.Draw(banner_img), banner_img)
banner_img.save(f"src/main/resources/assets/{ID}/textures/gui/creative_banner.png")

L = {
    "itemGroup.create_gangways": "Create Simulated: Gangways & Bellows",
    "block.create_gangways.bellows_gangway": "Резиновая гармошка (Межвагонный переход)",
    "block.create_gangways.rubber_cushion_gangway": "Мягкий переход (Резиновое суфле)",
    "block.create_gangways.coupling_gangway": "Силовой переход-сцепка",
    "block.create_gangways.metal_gangway": "Крепкий металлический переход",
    "block.create_gangways.broken_rusted_gangway": "Сломанный ржавый переход (Трофей)",
    "block.create_gangways.air_compressor": "Компрессор сжатого воздуха (2x2x1)",
    "block.create_gangways.hose_beam_air": "Балка со шлангом: Сжатый воздух",
    "block.create_gangways.hose_beam_brake_valve": "Балка со шлангом: Воздушные тормоза",
    "block.create_gangways.hose_beam_brake_line": "Балка со шлангом: Магистральный тормоз",
    "item.create_gangways.rubber_lubricant": "Смазка для резины"
}
wf(f"src/main/resources/assets/{ID}/lang/en_us.json", json.dumps(L, ensure_ascii=False))
wf(f"src/main/resources/assets/{ID}/lang/ru_ru.json", json.dumps(L, ensure_ascii=False))

# JAVA: HorizontalDirectionalBlock + Dynamic 3D Stretching Bridge + Create Simulated Tab Integration + Creative Banner
wf(f"{PKG}/block/GangwayBlock.java", """package com.filin.create_gangways.block;

import com.filin.create_gangways.CreateGangwaysMod;
import com.mojang.serialization.MapCodec;
import net.minecraft.core.BlockPos;
import net.minecraft.core.Direction;
import net.minecraft.network.chat.Component;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.sounds.SoundEvents;
import net.minecraft.sounds.SoundSource;
import net.minecraft.util.RandomSource;
import net.minecraft.world.InteractionHand;
import net.minecraft.world.InteractionResult;
import net.minecraft.world.ItemInteractionResult;
import net.minecraft.world.entity.EquipmentSlot;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.item.Item;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.item.TooltipFlag;
import net.minecraft.world.item.context.BlockPlaceContext;
import net.minecraft.world.level.BlockGetter;
import net.minecraft.world.level.Level;
import net.minecraft.world.level.block.Block;
import net.minecraft.world.level.block.EntityBlock;
import net.minecraft.world.level.block.HorizontalDirectionalBlock;
import net.minecraft.world.level.block.entity.BlockEntity;
import net.minecraft.world.level.block.state.BlockState;
import net.minecraft.world.level.block.state.StateDefinition;
import net.minecraft.world.level.block.state.properties.BooleanProperty;
import net.minecraft.world.level.block.state.properties.IntegerProperty;
import net.minecraft.world.phys.BlockHitResult;
import net.minecraft.world.phys.shapes.CollisionContext;
import net.minecraft.world.phys.shapes.Shapes;
import net.minecraft.world.phys.shapes.VoxelShape;
import java.util.List;

public class GangwayBlock extends HorizontalDirectionalBlock implements EntityBlock {
    public enum Type { BELLOWS, CUSHION, COUPLING, METAL }
    public static final MapCodec<GangwayBlock> CODEC = simpleCodec(p -> new GangwayBlock(p, Type.BELLOWS));
    public static final IntegerProperty STAGE = IntegerProperty.create("stage", 0, 4);
    public static final BooleanProperty COUPLE = BooleanProperty.create("couple");
    private final Type type;

    public GangwayBlock(Properties p, Type t) {
        super(p);
        this.type = t;
        registerDefaultState(stateDefinition.any().setValue(FACING, Direction.NORTH).setValue(STAGE, t == Type.CUSHION ? 4 : 0).setValue(COUPLE, true));
    }

    @Override
    protected MapCodec<? extends HorizontalDirectionalBlock> codec() { return CODEC; }

    @Override
    protected void createBlockStateDefinition(StateDefinition.Builder<Block, BlockState> b) {
        b.add(FACING, STAGE, COUPLE);
    }

    @Override
    public BlockState getStateForPlacement(BlockPlaceContext ctx) {
        return defaultBlockState().setValue(FACING, ctx.getHorizontalDirection().getOpposite());
    }

    @Override
    public VoxelShape getCollisionShape(BlockState state, BlockGetter level, BlockPos pos, CollisionContext ctx) {
        return Shapes.empty();
    }

    @Override
    public BlockEntity newBlockEntity(BlockPos pos, BlockState state) {
        return new GangwayBlockEntity(pos, state);
    }

    @Override
    public boolean isRandomlyTicking(BlockState s) { return true; }

    @Override
    protected void randomTick(BlockState s, ServerLevel l, BlockPos p, RandomSource r) {
        int v = s.getValue(STAGE);
        if (type == Type.CUSHION && v > 0) l.setBlock(p, s.setValue(STAGE, v - 1), 3);
        else if (type != Type.CUSHION && v < 4) l.setBlock(p, s.setValue(STAGE, v + 1), 3);
    }

    @Override
    protected ItemInteractionResult useItemOn(ItemStack st, BlockState s, Level l, BlockPos p, Player pl, InteractionHand h, BlockHitResult hit) {
        if (st.is(CreateGangwaysMod.RUBBER_LUBRICANT.get()) && type != Type.METAL) {
            if (!l.isClientSide) {
                l.setBlock(p, s.setValue(STAGE, 0), 3);
                l.playSound(null, p, SoundEvents.HONEY_BLOCK_SLIDE, SoundSource.BLOCKS, 1f, 1.2f);
                if (!pl.isCreative()) st.hurtAndBreak(1, pl, h == InteractionHand.MAIN_HAND ? EquipmentSlot.MAINHAND : EquipmentSlot.OFFHAND);
                pl.displayClientMessage(Component.literal("§aРезина смазана! Твёрдость: 0%"), true);
            }
            return ItemInteractionResult.sidedSuccess(l.isClientSide);
        }
        if (type == Type.CUSHION && pl.getOffhandItem().getDescriptionId().contains("backtank")) {
            if (!l.isClientSide) {
                l.setBlock(p, s.setValue(STAGE, 4), 3);
                l.playSound(null, p, SoundEvents.BUBBLE_COLUMN_UPWARDS_AMBIENT, SoundSource.BLOCKS, 1f, 1.5f);
                pl.displayClientMessage(Component.literal("§bСуфле накачано сжатым воздухом: 100%"), true);
            }
            return ItemInteractionResult.sidedSuccess(l.isClientSide);
        }
        return super.useItemOn(st, s, l, p, pl, h, hit);
    }

    @Override
    protected InteractionResult useWithoutItem(BlockState s, Level l, BlockPos p, Player pl, BlockHitResult hit) {
        if (!l.isClientSide) {
            int pct = s.getValue(STAGE) * 25;
            if (type == Type.METAL && pl.isShiftKeyDown()) {
                boolean n = !s.getValue(COUPLE);
                l.setBlock(p, s.setValue(COUPLE, n), 3);
                l.playSound(null, p, SoundEvents.IRON_TRAPDOOR_CLOSE, SoundSource.BLOCKS, 1f, n ? 1.1f : 0.7f);
                pl.displayClientMessage(Component.literal(n ? "§6Режим: [Сцепка + Переход]" : "§eРежим: [Только переход]"), true);
                return InteractionResult.SUCCESS;
            }
            pl.displayClientMessage(Component.literal(type == Type.METAL ? "§7Ржавость: §6" + pct + "% §7| Сцепка: " + (s.getValue(COUPLE) ? "§aВКЛ" : "§cВЫКЛ") : type == Type.CUSHION ? "§bВоздух: " + pct + "%" : "§7Твёрдость резины: §e" + pct + "%"), true);
        }
        return InteractionResult.SUCCESS;
    }

    @Override
    public void appendHoverText(ItemStack stack, Item.TooltipContext ctx, List<Component> tooltip, TooltipFlag flag) {
        switch (type) {
            case BELLOWS -> tooltip.add(Component.literal("§7Автоматически стыкуется и растягивается к встречному переходу на расстоянии до 3 блоков."));
            case RUBBER_CUSHION -> tooltip.add(Component.literal("§7Мягкое суфле: накачивается баллоном в левой руке, стыкуется с встречным переходом."));
            case COUPLING -> tooltip.add(Component.literal("§7Силовой переход 2-в-1: выдерживает резкие повороты и сцепляет вагоны."));
            case METAL -> tooltip.add(Component.literal("§7Стальной переход. Shift+ПКМ: режим сцепки. Ржавеет под дождём."));
        }
    }
}
""")

wf(f"{PKG}/block/FacingDecorBlock.java", """package com.filin.create_gangways.block;

import com.mojang.serialization.MapCodec;
import net.minecraft.core.Direction;
import net.minecraft.world.item.context.BlockPlaceContext;
import net.minecraft.world.level.block.Block;
import net.minecraft.world.level.block.HorizontalDirectionalBlock;
import net.minecraft.world.level.block.state.BlockState;
import net.minecraft.world.level.block.state.StateDefinition;

public class FacingDecorBlock extends HorizontalDirectionalBlock {
    public static final MapCodec<FacingDecorBlock> CODEC = simpleCodec(FacingDecorBlock::new);

    public FacingDecorBlock(Properties props) {
        super(props);
        registerDefaultState(stateDefinition.any().setValue(FACING, Direction.NORTH));
    }

    @Override
    protected MapCodec<? extends HorizontalDirectionalBlock> codec() { return CODEC; }

    @Override
    protected void createBlockStateDefinition(StateDefinition.Builder<Block, BlockState> b) { b.add(FACING); }

    @Override
    public BlockState getStateForPlacement(BlockPlaceContext ctx) {
        return defaultBlockState().setValue(FACING, ctx.getHorizontalDirection().getOpposite());
    }
}
""")

wf(f"{PKG}/block/GangwayBlockEntity.java", """package com.filin.create_gangways.block;

import com.filin.create_gangways.CreateGangwaysMod;
import net.minecraft.core.BlockPos;
import net.minecraft.world.level.block.entity.BlockEntity;
import net.minecraft.world.level.block.state.BlockState;

public class GangwayBlockEntity extends BlockEntity {
    public GangwayBlockEntity(BlockPos pos, BlockState state) {
        super(CreateGangwaysMod.GANGWAY_BE.get(), pos, state);
    }
}
""")

wf(f"{PKG}/client/GangwayRenderer.java", """package com.filin.create_gangways.client;

import com.filin.create_gangways.CreateGangwaysMod;
import com.filin.create_gangways.block.GangwayBlock;
import com.filin.create_gangways.block.GangwayBlockEntity;
import com.mojang.blaze3d.vertex.PoseStack;
import com.mojang.blaze3d.vertex.VertexConsumer;
import com.mojang.math.Axis;
import net.minecraft.client.renderer.MultiBufferSource;
import net.minecraft.client.renderer.RenderType;
import net.minecraft.client.renderer.blockentity.BlockEntityRenderer;
import net.minecraft.client.renderer.blockentity.BlockEntityRendererProvider;
import net.minecraft.client.renderer.texture.OverlayTexture;
import net.minecraft.core.BlockPos;
import net.minecraft.core.Direction;
import net.minecraft.resources.ResourceLocation;
import net.minecraft.world.level.Level;
import net.minecraft.world.level.block.state.BlockState;
import org.joml.Matrix4f;

public class GangwayRenderer implements BlockEntityRenderer<GangwayBlockEntity> {
    private static final ResourceLocation TEX = ResourceLocation.fromNamespaceAndPath(CreateGangwaysMod.MODID, "textures/block/bellows_gangway.png");

    public GangwayRenderer(BlockEntityRendererProvider.Context ctx) {}

    @Override
    public void render(GangwayBlockEntity be, float partialTick, PoseStack poseStack, MultiBufferSource buffer, int packedLight, int packedOverlay) {
        Level level = be.getLevel();
        if (level == null) return;
        BlockState state = be.getBlockState();
        if (!(state.getBlock() instanceof GangwayBlock)) return;
        Direction facing = state.getValue(GangwayBlock.FACING);

        // Scan up to 4 blocks ahead for an opposite gangway to connect and stretch!
        int gapBlocks = 0;
        for (int dist = 1; dist <= 4; dist++) {
            BlockPos targetPos = be.getBlockPos().relative(facing, dist);
            BlockState targetState = level.getBlockState(targetPos);
            if (targetState.getBlock() instanceof GangwayBlock && targetState.getValue(GangwayBlock.FACING) == facing.getOpposite()) {
                gapBlocks = dist;
                break;
            }
        }
        if (gapBlocks == 0) return;

        poseStack.pushPose();
        poseStack.translate(0.5, 0.0, 0.5);
        float rotY = switch (facing) {
            case NORTH -> 0f;
            case SOUTH -> 180f;
            case WEST -> 90f;
            case EAST -> -90f;
            default -> 0f;
        };
        poseStack.mulPose(Axis.YP.rotationDegrees(rotY));

        VertexConsumer vc = buffer.getBuffer(RenderType.entityCutoutNoCull(TEX));
        float totalDist = (float) gapBlocks;
        int folds = Math.max(4, gapBlocks * 4);
        float step = totalDist / folds;

        for (int i = 0; i < folds; i++) {
            float z0 = -0.5f - i * step;
            float z1 = z0 - step;
            float ridge = (i % 2 == 0) ? 0.06f : 0.0f;
            float xL = -0.75f - ridge;
            float xR = 0.75f + ridge;
            float yB = 0.02f;
            float yT = 2.35f + ridge;

            Matrix4f mat = poseStack.last().pose();
            // Left wall
            quad(vc, mat, xL, yB, z0, xL, yT, z0, xL, yT, z1, xL, yB, z1, packedLight);
            // Right wall
            quad(vc, mat, xR, yB, z1, xR, yT, z1, xR, yT, z0, xR, yB, z0, packedLight);
            // Roof
            quad(vc, mat, xL, yT, z0, xR, yT, z0, xR, yT, z1, xL, yT, z1, packedLight);
            // Floor bridge
            quad(vc, mat, xL, yB, z1, xR, yB, z1, xR, yB, z0, xL, yB, z0, packedLight);
        }
        poseStack.popPose();
    }

    private void quad(VertexConsumer vc, Matrix4f m, float x1, float y1, float z1, float x2, float y2, float z2, float x3, float y3, float z3, float x4, float y4, float z4, int light) {
        vc.addVertex(m, x1, y1, z1).setColor(255, 255, 255, 255).setUv(0f, 0f).setOverlay(OverlayTexture.NO_OVERLAY).setLight(light).setNormal(0f, 1f, 0f);
        vc.addVertex(m, x2, y2, z2).setColor(255, 255, 255, 255).setUv(0f, 1f).setOverlay(OverlayTexture.NO_OVERLAY).setLight(light).setNormal(0f, 1f, 0f);
        vc.addVertex(m, x3, y3, z3).setColor(255, 255, 255, 255).setUv(1f, 1f).setOverlay(OverlayTexture.NO_OVERLAY).setLight(light).setNormal(0f, 1f, 0f);
        vc.addVertex(m, x4, y4, z4).setColor(255, 255, 255, 255).setUv(1f, 0f).setOverlay(OverlayTexture.NO_OVERLAY).setLight(light).setNormal(0f, 1f, 0f);
    }
}
""")

wf(f"{PKG}/client/ClientEvents.java", """package com.filin.create_gangways.client;

import com.filin.create_gangways.CreateGangwaysMod;
import net.minecraft.client.gui.GuiGraphics;
import net.minecraft.client.gui.screens.inventory.CreativeModeInventoryScreen;
import net.minecraft.resources.ResourceLocation;
import net.neoforged.api.distmarker.Dist;
import net.neoforged.bus.api.SubscribeEvent;
import net.neoforged.fml.common.EventBusSubscriber;
import net.neoforged.neoforge.client.event.EntityRenderersEvent;
import net.neoforged.neoforge.client.event.ScreenEvent;

@EventBusSubscriber(modid = CreateGangwaysMod.MODID, value = Dist.CLIENT)
public class ClientEvents {
    private static final ResourceLocation BANNER_TEX = ResourceLocation.fromNamespaceAndPath(CreateGangwaysMod.MODID, "textures/gui/creative_banner.png");

    @SubscribeEvent
    public static void onRenderCreativeScreen(ScreenEvent.Render.Post event) {
        if (event.getScreen() instanceof CreativeModeInventoryScreen screen) {
            if (screen.getSelectedTab() == CreateGangwaysMod.TAB.get()) {
                GuiGraphics gg = event.getGuiGraphics();
                int x = screen.getGuiLeft() + 9;
                int y = screen.getGuiTop() + 18;
                boolean hovered = event.getMouseX() >= x && event.getMouseX() <= x + 162 && event.getMouseY() >= y && event.getMouseY() <= y + 18;
                int vOffset = hovered ? 18 : 0;
                gg.blit(BANNER_TEX, x, y, 0, vOffset, 162, 18, 162, 36);
            }
        }
    }

    @EventBusSubscriber(modid = CreateGangwaysMod.MODID, value = Dist.CLIENT, bus = EventBusSubscriber.Bus.MOD)
    public static class ModBusClient {
        @SubscribeEvent
        public static void registerRenderers(EntityRenderersEvent.RegisterRenderers event) {
            event.registerBlockEntityRenderer(CreateGangwaysMod.GANGWAY_BE.get(), GangwayRenderer::new);
        }
    }
}
""")

wf(f"{PKG}/CreateGangwaysMod.java", """package com.filin.create_gangways;

import com.filin.create_gangways.block.*;
import net.minecraft.core.registries.Registries;
import net.minecraft.network.chat.Component;
import net.minecraft.world.item.*;
import net.minecraft.world.level.block.*;
import net.minecraft.world.level.block.entity.BlockEntityType;
import net.minecraft.world.level.block.state.BlockBehaviour;
import net.neoforged.bus.api.IEventBus;
import net.neoforged.fml.common.Mod;
import net.neoforged.neoforge.event.BuildCreativeModeTabContentsEvent;
import net.neoforged.neoforge.registries.*;
import java.util.Locale;

@Mod(CreateGangwaysMod.MODID)
public class CreateGangwaysMod {
    public static final String MODID = "create_gangways";
    public static final DeferredRegister.Blocks BLOCKS = DeferredRegister.createBlocks(MODID);
    public static final DeferredRegister.Items ITEMS = DeferredRegister.createItems(MODID);
    public static final DeferredRegister<BlockEntityType<?>> BES = DeferredRegister.create(Registries.BLOCK_ENTITY_TYPE, MODID);
    public static final DeferredRegister<CreativeModeTab> TABS = DeferredRegister.create(Registries.CREATIVE_MODE_TAB, MODID);

    public static final DeferredBlock<Block> BELLOWS = BLOCKS.register("bellows_gangway", () -> new GangwayBlock(BlockBehaviour.Properties.of().strength(2f).noOcclusion().sound(SoundType.WOOL), GangwayBlock.Type.BELLOWS));
    public static final DeferredItem<BlockItem> BELLOWS_I = ITEMS.registerSimpleBlockItem(BELLOWS);

    public static final DeferredBlock<Block> CUSHION = BLOCKS.register("rubber_cushion_gangway", () -> new GangwayBlock(BlockBehaviour.Properties.of().strength(2.5f).noOcclusion().sound(SoundType.WOOL), GangwayBlock.Type.CUSHION));
    public static final DeferredItem<BlockItem> CUSHION_I = ITEMS.registerSimpleBlockItem(CUSHION);

    public static final DeferredBlock<Block> COUPLING = BLOCKS.register("coupling_gangway", () -> new GangwayBlock(BlockBehaviour.Properties.of().strength(3.5f).noOcclusion().sound(SoundType.CHAIN), GangwayBlock.Type.COUPLING));
    public static final DeferredItem<BlockItem> COUPLING_I = ITEMS.registerSimpleBlockItem(COUPLING);

    public static final DeferredBlock<Block> METAL = BLOCKS.register("metal_gangway", () -> new GangwayBlock(BlockBehaviour.Properties.of().strength(5f).noOcclusion().sound(SoundType.METAL), GangwayBlock.Type.METAL));
    public static final DeferredItem<BlockItem> METAL_I = ITEMS.registerSimpleBlockItem(METAL);

    public static final DeferredBlock<Block> BROKEN = BLOCKS.register("broken_rusted_gangway", () -> new FacingDecorBlock(BlockBehaviour.Properties.of().strength(2f).noOcclusion().sound(SoundType.METAL)));
    public static final DeferredItem<BlockItem> BROKEN_I = ITEMS.registerSimpleBlockItem(BROKEN);

    public static final DeferredBlock<Block> COMP = BLOCKS.register("air_compressor", () -> new FacingDecorBlock(BlockBehaviour.Properties.of().strength(4f).noOcclusion().sound(SoundType.COPPER)));
    public static final DeferredItem<BlockItem> COMP_I = ITEMS.registerSimpleBlockItem(COMP);

    public static final DeferredBlock<Block> H_AIR = BLOCKS.register("hose_beam_air", () -> new FacingDecorBlock(BlockBehaviour.Properties.of().strength(3f).noOcclusion().sound(SoundType.METAL)));
    public static final DeferredItem<BlockItem> H_AIR_I = ITEMS.registerSimpleBlockItem(H_AIR);

    public static final DeferredBlock<Block> H_VALVE = BLOCKS.register("hose_beam_brake_valve", () -> new FacingDecorBlock(BlockBehaviour.Properties.of().strength(3f).noOcclusion().sound(SoundType.METAL)));
    public static final DeferredItem<BlockItem> H_VALVE_I = ITEMS.registerSimpleBlockItem(H_VALVE);

    public static final DeferredBlock<Block> H_LINE = BLOCKS.register("hose_beam_brake_line", () -> new FacingDecorBlock(BlockBehaviour.Properties.of().strength(3f).noOcclusion().sound(SoundType.METAL)));
    public static final DeferredItem<BlockItem> H_LINE_I = ITEMS.registerSimpleBlockItem(H_LINE);

    public static final DeferredItem<Item> RUBBER_LUBRICANT = ITEMS.register("rubber_lubricant", () -> new Item(new Item.Properties().durability(32)));

    public static final DeferredHolder<BlockEntityType<?>, BlockEntityType<GangwayBlockEntity>> GANGWAY_BE = BES.register("gangway_be",
            () -> BlockEntityType.Builder.of(GangwayBlockEntity::new, BELLOWS.get(), CUSHION.get(), COUPLING.get(), METAL.get()).build(null));

    public static final DeferredHolder<CreativeModeTab, CreativeModeTab> TAB = TABS.register("tab", () -> CreativeModeTab.builder()
            .title(Component.translatable("itemGroup.create_gangways"))
            .icon(() -> new ItemStack(BELLOWS_I.get()))
            .displayItems((p, o) -> {
                // Leave top 9-slot row empty for animated banner
                for (int i = 0; i < 9; i++) o.accept(ItemStack.EMPTY);
                o.accept(BELLOWS_I.get());
                o.accept(CUSHION_I.get());
                o.accept(COUPLING_I.get());
                o.accept(METAL_I.get());
                o.accept(BROKEN_I.get());
                o.accept(RUBBER_LUBRICANT.get());
                o.accept(COMP_I.get());
                o.accept(H_AIR_I.get());
                o.accept(H_VALVE_I.get());
                o.accept(H_LINE_I.get());
            }).build());

    public CreateGangwaysMod(IEventBus b) {
        BLOCKS.register(b);
        ITEMS.register(b);
        BES.register(b);
        TABS.register(b);
        b.addListener(this::onBuildTabContents);
    }

    private void onBuildTabContents(BuildCreativeModeTabContentsEvent event) {
        String key = event.getTabKey().location().toString().toLowerCase(Locale.ROOT);
        String title = event.getTab().getDisplayName().getString().toLowerCase(Locale.ROOT);
        if (key.contains("aeronautics") || key.contains("simulated") || key.contains("loconautics") || title.contains("simulated") || title.contains("aeronautics")) {
            event.accept(BELLOWS_I.get());
            event.accept(CUSHION_I.get());
            event.accept(COUPLING_I.get());
            event.accept(METAL_I.get());
            event.accept(BROKEN_I.get());
            event.accept(RUBBER_LUBRICANT.get());
            event.accept(COMP_I.get());
            event.accept(H_AIR_I.get());
            event.accept(H_VALVE_I.get());
            event.accept(H_LINE_I.get());
        }
    }
}
""")
print("V0.2.0 GENERATED SUCCESSFULLY!")
