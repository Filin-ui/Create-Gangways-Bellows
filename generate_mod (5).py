import os, json
from PIL import Image, ImageDraw

ID = "create_gangways"
PKG = f"src/main/java/com/filin/{ID}"

for d in [
    f"{PKG}/block",
    "src/main/resources/META-INF",
    f"src/main/resources/assets/{ID}/blockstates",
    f"src/main/resources/assets/{ID}/models/block",
    f"src/main/resources/assets/{ID}/models/item",
    f"src/main/resources/assets/{ID}/textures/block",
    f"src/main/resources/assets/{ID}/textures/item",
    f"src/main/resources/assets/{ID}/lang",
]:
    os.makedirs(d, exist_ok=True)

def wf(p, c):
    with open(p, "w", encoding="utf-8") as f:
        f.write(c.lstrip("\n"))

wf("settings.gradle", """
pluginManagement { repositories { gradlePluginPortal(); maven { url = 'https://maven.neoforged.net/releases' } } }
plugins { id 'org.gradle.toolchains.foojay-resolver-convention' version '0.8.0' }
rootProject.name = 'create_gangways'
""")

wf("gradle.properties", """
org.gradle.jvmargs=-Xmx3G
org.gradle.daemon=false
minecraft_version=1.21.1
neo_version=21.1.77
mod_id=create_gangways
mod_name=Create: Gangways & Bellows
mod_version=0.1.2-beta
mod_group_id=com.filin.create_gangways
""")

wf("build.gradle", """
plugins { id 'java-library'; id 'net.neoforged.moddev' version '2.0.42-beta' }
version = mod_version
group = mod_group_id
base { archivesName = mod_id }
java.toolchain.languageVersion = JavaLanguageVersion.of(21)
neoForge { version = project.neo_version; mods { "${mod_id}" { sourceSet(sourceSets.main) } } }
repositories { mavenCentral() }
tasks.withType(JavaCompile).configureEach { options.encoding = 'UTF-8' }
""")

wf("src/main/resources/META-INF/neoforge.mods.toml", """
modLoader="javafml"
loaderVersion="[4,)"
license="MIT"
[[mods]]
modId="create_gangways"
version="0.1.2-beta"
displayName="Create: Gangways & Bellows"
logoFile="logo.png"
authors="Filin-ui"
description="Realistic train gangways, bellows, pneumatic air brakes and compressor."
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
    fn(ImageDraw.Draw(img))
    img.save(path)

def draw_logo(d):
    d.ellipse((3, 3, 60, 60), fill=(26, 68, 122, 255), outline=(145, 200, 255, 255), width=3)
    d.ellipse((7, 7, 56, 56), outline=(65, 125, 190, 255), width=1)
    for x in range(16, 48, 4):
        c = (38, 41, 46, 255) if (x // 4) % 2 == 0 else (68, 73, 82, 255)
        d.rectangle((x, 18, x + 3, 45), fill=c)
    d.rectangle((12, 16, 16, 47), fill=(195, 152, 68, 255))
    d.rectangle((47, 16, 51, 47), fill=(195, 152, 68, 255))

tex("src/main/resources/logo.png", 64, draw_logo)

def draw_lubricant(d):
    grid = [
        "................",
        "............OO..",
        "...........OTTO.",
        "..........OTTO..",
        ".........OGGO...",
        ".......OOBBGO...",
        "......OHBBBBBO..",
        ".....OHBWWBBBO..",
        "....OHBWWWWBO...",
        "...OHBAWWWBO....",
        "..OHBBAAWBO.....",
        ".OHBBBBBO.......",
        ".OBBBBBO........",
        ".OBBBO..........",
        "..OOO...........",
        "................",
    ]
    pal = {
        "O": (14, 15, 18, 255),
        "B": (32, 35, 40, 255),
        "H": (64, 69, 78, 255),
        "W": (228, 232, 236, 255),
        "A": (52, 150, 225, 255),
        "G": (205, 160, 68, 255),
        "T": (190, 196, 204, 255),
    }
    for y, row in enumerate(grid):
        for x, ch in enumerate(row):
            if ch in pal:
                d.point((x, y), fill=pal[ch])

tex(f"src/main/resources/assets/{ID}/textures/item/rubber_lubricant.png", 16, draw_lubricant)

def draw_bellows(d):
    for x in range(0, 16, 2):
        c = (34, 36, 40, 255) if (x // 2) % 2 == 0 else (62, 66, 73, 255)
        d.rectangle((x, 0, x + 1, 15), fill=c)
    d.rectangle((0, 0, 1, 15), fill=(95, 102, 112, 255))
    d.rectangle((14, 0, 15, 15), fill=(95, 102, 112, 255))
    for y in range(2, 15, 4):
        d.point((0, y), fill=(155, 162, 172, 255))
        d.point((15, y), fill=(155, 162, 172, 255))

def draw_cushion(d):
    d.rectangle((0, 0, 15, 15), fill=(26, 28, 32, 255))
    d.rectangle((2, 1, 13, 14), fill=(44, 48, 54, 255))
    d.rectangle((4, 2, 6, 13), fill=(68, 73, 82, 255))
    d.rectangle((9, 2, 11, 13), fill=(68, 73, 82, 255))

def draw_coupling(d):
    draw_bellows(d)
    d.rectangle((0, 0, 2, 15), fill=(195, 150, 65, 255))
    d.rectangle((13, 0, 15, 15), fill=(195, 150, 65, 255))
    d.rectangle((0, 0, 15, 1), fill=(150, 112, 45, 255))
    d.rectangle((0, 14, 15, 15), fill=(150, 112, 45, 255))

def draw_metal(d):
    d.rectangle((0, 0, 15, 15), fill=(76, 82, 90, 255))
    d.rectangle((1, 1, 14, 14), fill=(108, 115, 126, 255))
    d.rectangle((2, 2, 13, 13), fill=(88, 95, 104, 255))
    for i in range(2, 14, 3):
        d.point((i, 1), fill=(155, 162, 172, 255))
        d.point((i, 14), fill=(155, 162, 172, 255))

def draw_rusted(d):
    draw_metal(d)
    for x1, y1, x2, y2 in [(1, 1, 6, 6), (8, 2, 14, 8), (2, 8, 8, 14), (9, 9, 15, 15)]:
        d.rectangle((x1, y1, x2, y2), fill=(132, 58, 24, 255))
        d.rectangle((x1 + 1, y1 + 1, x2 - 1, y2 - 1), fill=(166, 82, 34, 255))

def draw_comp(d):
    d.rectangle((0, 0, 15, 15), fill=(175, 132, 58, 255))
    d.rectangle((1, 1, 14, 14), fill=(62, 66, 72, 255))
    for y in range(2, 14, 2):
        d.rectangle((2, y, 13, y), fill=(28, 30, 34, 255))
    d.rectangle((0, 0, 15, 2), fill=(205, 160, 72, 255))
    d.rectangle((0, 13, 15, 15), fill=(205, 160, 72, 255))

def draw_hose(d, accent):
    d.rectangle((0, 0, 15, 15), fill=(58, 62, 68, 255))
    for y in range(0, 16, 2):
        d.rectangle((1, y, 14, y), fill=(26, 28, 32, 255))
    d.rectangle((2, 4, 13, 6), fill=accent)
    d.rectangle((2, 10, 13, 12), fill=(195, 152, 68, 255))

TEX_FNS = {
    "bellows_gangway": draw_bellows,
    "rubber_cushion_gangway": draw_cushion,
    "coupling_gangway": draw_coupling,
    "metal_gangway": draw_metal,
    "broken_rusted_gangway": draw_rusted,
    "air_compressor": draw_comp,
    "hose_beam_air": lambda d: draw_hose(d, (55, 145, 215, 255)),
    "hose_beam_brake_valve": lambda d: draw_hose(d, (190, 62, 45, 255)),
    "hose_beam_brake_line": lambda d: draw_hose(d, (215, 170, 52, 255)),
}

def bx(x1, y1, z1, x2, y2, z2):
    f = {"texture": "#all"}
    return {"from": [x1, y1, z1], "to": [x2, y2, z2], "faces": {"north": f, "south": f, "east": f, "west": f, "up": f, "down": f}}

M = {
    "bellows_gangway": [bx(1, 0, 0, 3, 16, 16), bx(13, 0, 0, 15, 16, 16), bx(1, 14, 0, 15, 16, 16), bx(1, 0, 0, 15, 2, 16)],
    "rubber_cushion_gangway": [bx(1, 0, 2, 4, 16, 14), bx(12, 0, 2, 15, 16, 14), bx(1, 13, 2, 15, 16, 14)],
    "coupling_gangway": [bx(0, 0, 0, 3, 16, 16), bx(13, 0, 0, 16, 16, 16), bx(0, 13, 0, 16, 16, 16), bx(0, 0, 0, 16, 2, 16)],
    "metal_gangway": [bx(1, 0, 3, 3, 16, 13), bx(13, 0, 3, 15, 16, 13), bx(1, 14, 3, 15, 16, 13), bx(1, 0, 1, 15, 2, 15)],
    "broken_rusted_gangway": [bx(1, 0, 5, 3, 13, 11), bx(13, 0, 5, 15, 9, 11), bx(2, 0, 2, 14, 2, 14)],
    "air_compressor": [bx(0, 0, 0, 16, 14, 16), bx(2, 14, 2, 14, 16, 14)],
    "hose_beam_air": [bx(0, 11, 5, 16, 16, 11), bx(4, 3, 7, 6, 11, 9), bx(10, 4, 7, 12, 11, 9)],
    "hose_beam_brake_valve": [bx(0, 11, 5, 16, 16, 11), bx(6, 2, 6, 10, 11, 10)],
    "hose_beam_brake_line": [bx(0, 11, 5, 16, 16, 11), bx(3, 2, 7, 5, 11, 9), bx(11, 2, 7, 13, 11, 9)],
}

for k, el in M.items():
    tex(f"src/main/resources/assets/{ID}/textures/block/{k}.png", 16, TEX_FNS[k])
    wf(f"src/main/resources/assets/{ID}/blockstates/{k}.json", json.dumps({
        "variants": {
            "facing=north": {"model": f"{ID}:block/{k}"},
            "facing=east": {"model": f"{ID}:block/{k}", "y": 90},
            "facing=south": {"model": f"{ID}:block/{k}", "y": 180},
            "facing=west": {"model": f"{ID}:block/{k}", "y": 270},
        }
    }))
    wf(f"src/main/resources/assets/{ID}/models/block/{k}.json", json.dumps({
        "parent": "minecraft:block/block",
        "textures": {"all": f"{ID}:block/{k}", "particle": f"{ID}:block/{k}"},
        "elements": el
    }))
    wf(f"src/main/resources/assets/{ID}/models/item/{k}.json", json.dumps({"parent": f"{ID}:block/{k}"}))

wf(f"src/main/resources/assets/{ID}/models/item/rubber_lubricant.json", json.dumps({
    "parent": "minecraft:item/generated",
    "textures": {"layer0": f"{ID}:item/rubber_lubricant"}
}))

L = {
    "itemGroup.create_gangways": "Create: Gangways & Bellows",
    "block.create_gangways.bellows_gangway": "Резиновая гармошка",
    "block.create_gangways.rubber_cushion_gangway": "Мягкий переход (Суфле)",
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

wf(f"{PKG}/block/FacingDecorBlock.java", """
package com.filin.create_gangways.block;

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
        this.registerDefaultState(this.stateDefinition.any().setValue(FACING, Direction.NORTH));
    }

    @Override
    protected MapCodec<? extends HorizontalDirectionalBlock> codec() { return CODEC; }

    @Override
    protected void createBlockStateDefinition(StateDefinition.Builder<Block, BlockState> builder) {
        builder.add(FACING);
    }

    @Override
    public BlockState getStateForPlacement(BlockPlaceContext ctx) {
        return this.defaultBlockState().setValue(FACING, ctx.getHorizontalDirection().getOpposite());
    }
}
""")

wf(f"{PKG}/block/GangwayBlock.java", """
package com.filin.create_gangways.block;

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
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.item.context.BlockPlaceContext;
import net.minecraft.world.level.Level;
import net.minecraft.world.level.block.Block;
import net.minecraft.world.level.block.HorizontalDirectionalBlock;
import net.minecraft.world.level.block.state.BlockState;
import net.minecraft.world.level.block.state.StateDefinition;
import net.minecraft.world.level.block.state.properties.BooleanProperty;
import net.minecraft.world.level.block.state.properties.IntegerProperty;
import net.minecraft.world.phys.BlockHitResult;

public class GangwayBlock extends HorizontalDirectionalBlock {
    public enum Type { BELLOWS, CUSHION, COUPLING, METAL }
    public static final MapCodec<GangwayBlock> CODEC = simpleCodec(p -> new GangwayBlock(p, Type.BELLOWS));
    public static final IntegerProperty STAGE = IntegerProperty.create("stage", 0, 4);
    public static final BooleanProperty COUPLE = BooleanProperty.create("couple");
    private final Type type;

    public GangwayBlock(Properties p, Type t) {
        super(p);
        this.type = t;
        registerDefaultState(stateDefinition.any()
            .setValue(FACING, Direction.NORTH)
            .setValue(STAGE, t == Type.CUSHION ? 4 : 0)
            .setValue(COUPLE, true));
    }

    @Override
    protected MapCodec<? extends HorizontalDirectionalBlock> codec() { return CODEC; }

    @Override
    protected void createBlockStateDefinition(StateDefinition.Builder<Block, BlockState> b) {
        b.add(FACING, STAGE, COUPLE);
    }

    @Override
    public BlockState getStateForPlacement(BlockPlaceContext ctx) {
        return this.defaultBlockState().setValue(FACING, ctx.getHorizontalDirection().getOpposite());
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
                if (!pl.isCreative()) {
                    st.hurtAndBreak(1, pl, h == InteractionHand.MAIN_HAND ? EquipmentSlot.MAINHAND : EquipmentSlot.OFFHAND);
                }
                pl.displayClientMessage(Component.literal("§aСмазано! Твёрдость: 0%"), true);
            }
            return ItemInteractionResult.sidedSuccess(l.isClientSide);
        }
        if (type == Type.CUSHION && pl.getOffhandItem().getDescriptionId().contains("backtank")) {
            if (!l.isClientSide) {
                l.setBlock(p, s.setValue(STAGE, 4), 3);
                l.playSound(null, p, SoundEvents.BUBBLE_COLUMN_UPWARDS_AMBIENT, SoundSource.BLOCKS, 1f, 1.5f);
                pl.displayClientMessage(Component.literal("§bСуфле накачано: 100%"), true);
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
                pl.displayClientMessage(Component.literal(n ? "§6[Сцепка + Переход]" : "§e[Только переход]"), true);
                return InteractionResult.SUCCESS;
            }
            pl.displayClientMessage(Component.literal(type == Type.METAL ? "§7Ржавость: §6" + pct + "%" : type == Type.CUSHION ? "§bВоздух: " + pct + "%" : "§7Твёрдость: §e" + pct + "%"), true);
        }
        return InteractionResult.SUCCESS;
    }
}
""")

wf(f"{PKG}/CreateGangwaysMod.java", """
package com.filin.create_gangways;

import com.filin.create_gangways.block.FacingDecorBlock;
import com.filin.create_gangways.block.GangwayBlock;
import net.minecraft.core.registries.Registries;
import net.minecraft.network.chat.Component;
import net.minecraft.world.item.*;
import net.minecraft.world.level.block.*;
import net.minecraft.world.level.block.state.BlockBehaviour;
import net.neoforged.bus.api.IEventBus;
import net.neoforged.fml.common.Mod;
import net.neoforged.neoforge.registries.*;

@Mod(CreateGangwaysMod.MODID)
public class CreateGangwaysMod {
    public static final String MODID = "create_gangways";
    public static final DeferredRegister.Blocks BLOCKS = DeferredRegister.createBlocks(MODID);
    public static final DeferredRegister.Items ITEMS = DeferredRegister.createItems(MODID);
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

    public static final DeferredHolder<CreativeModeTab, CreativeModeTab> TAB = TABS.register("tab", () -> CreativeModeTab.builder()
        .title(Component.translatable("itemGroup.create_gangways"))
        .icon(() -> new ItemStack(BELLOWS_I.get()))
        .displayItems((p, o) -> {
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
        TABS.register(b);
    }
}
""")
print("ALL GENERATED OK!")
