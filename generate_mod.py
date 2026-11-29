import os, json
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
mod_version=0.2.1-beta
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
version="0.2.1-beta"
displayName="Create: Gangways & Bellows"
logoFile="logo.png"
authors="Filin-ui"
description="Train gangways, bellows, pneumatic air brakes and compressor."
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

tex("src/main/resources/logo.png", 64, lambda d: (
    d.ellipse((4, 4, 59, 59), fill=(26, 68, 122, 255), outline=(145, 200, 255, 255), width=3),
    d.rectangle((16, 18, 47, 45), fill=(52, 56, 62, 255)),
    d.rectangle((12, 16, 16, 47), fill=(195, 152, 72, 255)),
    d.rectangle((47, 16, 51, 47), fill=(195, 152, 72, 255))
))

def draw_glue_tube(d):
    px = [
        "................",
        "...........##...",
        "..........#CC#..",
        ".........#CLLC#.",
        "........#BBBBBB#",
        ".......#GGGGGGG#",
        "......#GWWWWWG#.",
        ".....#GWSSSSWG#.",
        "....#GWWWWWWG#..",
        "...#GGGGGGGG#...",
        "..#GGGGGGGG#....",
        ".#GGGGGGGG#.....",
        ".#GGGGGGG#......",
        "..#GGGGG#.......",
        "...#####........",
        "................",
    ]
    pal = {
        "#": (18, 20, 24, 255),
        "C": (185, 190, 198, 255),
        "L": (235, 240, 248, 255),
        "B": (205, 160, 68, 255),
        "G": (36, 40, 46, 255),
        "W": (228, 232, 238, 255),
        "S": (52, 138, 224, 255),
    }
    for y, row in enumerate(px):
        for x, ch in enumerate(row):
            if ch in pal:
                d.point((x, y), fill=pal[ch])

tex(f"src/main/resources/assets/{ID}/textures/item/rubber_lubricant.png", 16, draw_glue_tube)

def make_block_tex(name, base, trim, accent, folds=False, rusted=False):
    def _draw(d):
        d.rectangle((0, 0, 15, 15), fill=base, outline=trim)
        for x in (2, 13):
            for y in (2, 7, 13):
                d.point((x, y), fill=accent)
        if folds:
            for y in range(2, 14, 3):
                d.line((1, y, 14, y), fill=(22, 24, 28, 255))
                d.line((1, y + 1, 14, y + 1), fill=accent)
        if rusted:
            for rx, ry in [(3, 4), (4, 5), (10, 3), (11, 9), (6, 11), (12, 12)]:
                d.rectangle((rx, ry, rx + 1, ry + 1), fill=(156, 68, 26, 255))
    tex(f"src/main/resources/assets/{ID}/textures/block/{name}.png", 16, _draw)

make_block_tex("bellows_gangway", (48, 52, 58, 255), (28, 30, 34, 255), (76, 82, 92, 255), folds=True)
make_block_tex("rubber_cushion_gangway", (32, 35, 40, 255), (18, 20, 23, 255), (62, 68, 76, 255))
make_block_tex("coupling_gangway", (74, 80, 88, 255), (192, 148, 66, 255), (115, 124, 136, 255), folds=True)
make_block_tex("metal_gangway", (112, 120, 130, 255), (68, 74, 82, 255), (165, 174, 186, 255))
make_block_tex("broken_rusted_gangway", (98, 72, 58, 255), (58, 36, 24, 255), (164, 72, 28, 255), rusted=True)
make_block_tex("air_compressor", (188, 142, 62, 255), (56, 60, 66, 255), (228, 182, 92, 255))
make_block_tex("hose_beam_air", (68, 74, 82, 255), (36, 40, 46, 255), (54, 142, 212, 255))
make_block_tex("hose_beam_brake_valve", (68, 74, 82, 255), (36, 40, 46, 255), (204, 62, 48, 255))
make_block_tex("hose_beam_brake_line", (68, 74, 82, 255), (36, 40, 46, 255), (212, 166, 54, 255))

def bx(x1, y1, z1, x2, y2, z2):
    f = {"texture": "#all"}
    return {"from": [x1, y1, z1], "to": [x2, y2, z2], "faces": {"north": f, "south": f, "east": f, "west": f, "up": f, "down": f}}

# Strictly within Minecraft's allowed [-16..32] coordinate range (32 = 2 full blocks tall!)
M = {
    "bellows_gangway": [bx(-2, 0, 0, 2, 32, 16), bx(14, 0, 0, 18, 32, 16), bx(-2, 29, 0, 18, 32, 16), bx(-2, 0, 0, 18, 2, 16)],
    "rubber_cushion_gangway": [bx(-2, 0, 2, 3, 32, 14), bx(13, 0, 2, 18, 32, 14), bx(-2, 28, 2, 18, 32, 14), bx(-2, 0, 2, 18, 2, 14)],
    "coupling_gangway": [bx(-3, 0, 0, 2, 32, 16), bx(14, 0, 0, 19, 32, 16), bx(-3, 28, 0, 19, 32, 16), bx(-3, 0, 0, 19, 2, 16)],
    "metal_gangway": [bx(-2, 0, 3, 2, 32, 13), bx(14, 0, 3, 18, 32, 13), bx(-2, 29, 3, 18, 32, 13), bx(-2, 0, 0, 18, 2, 16)],
    "broken_rusted_gangway": [bx(-2, 0, 4, 2, 22, 12), bx(14, 0, 4, 18, 15, 12), bx(0, 0, 1, 16, 2, 15)],
    "air_compressor": [bx(-8, 0, -8, 24, 14, 24), bx(-4, 14, -4, 20, 16, 20)],
    "hose_beam_air": [bx(-8, 11, 4, 24, 16, 12), bx(2, 2, 7, 5, 11, 9), bx(11, 3, 7, 14, 11, 9)],
    "hose_beam_brake_valve": [bx(-8, 11, 4, 24, 16, 12), bx(6, 1, 6, 10, 11, 10)],
    "hose_beam_brake_line": [bx(-8, 11, 4, 24, 16, 12), bx(1, 2, 7, 4, 11, 9), bx(12, 2, 7, 15, 11, 9)],
}

for k, el in M.items():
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

wf(f"{PKG}/block/FacingBlock.java", """
package com.filin.create_gangways.block;

import net.minecraft.core.Direction;
import net.minecraft.world.item.context.BlockPlaceContext;
import net.minecraft.world.level.block.Block;
import net.minecraft.world.level.block.HorizontalDirectionalBlock;
import net.minecraft.world.level.block.state.BlockState;
import net.minecraft.world.level.block.state.StateDefinition;
import net.minecraft.world.level.block.state.properties.DirectionProperty;

public class FacingBlock extends Block {
    public static final DirectionProperty FACING = HorizontalDirectionalBlock.FACING;

    public FacingBlock(Properties props) {
        super(props);
        this.registerDefaultState(this.stateDefinition.any().setValue(FACING, Direction.NORTH));
    }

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

wf(f"{PKG}/block/GangwayBlockEntity.java", """
package com.filin.create_gangways.block;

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

wf(f"{PKG}/block/GangwayBlock.java", """
package com.filin.create_gangways.block;

import com.filin.create_gangways.CreateGangwaysMod;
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
import net.minecraft.world.level.block.state.properties.DirectionProperty;
import net.minecraft.world.level.block.state.properties.IntegerProperty;
import net.minecraft.world.phys.BlockHitResult;
import net.minecraft.world.phys.shapes.CollisionContext;
import net.minecraft.world.phys.shapes.Shapes;
import net.minecraft.world.phys.shapes.VoxelShape;
import java.util.List;

public class GangwayBlock extends Block implements EntityBlock {
    public enum Type { BELLOWS, CUSHION, COUPLING, METAL }

    public static final DirectionProperty FACING = HorizontalDirectionalBlock.FACING;
    public static final IntegerProperty STAGE = IntegerProperty.create("stage", 0, 4);
    public static final BooleanProperty COUPLE = BooleanProperty.create("couple");
    private final Type type;

    public GangwayBlock(Properties p, Type t) {
        super(p);
        this.type = t;
        this.registerDefaultState(this.stateDefinition.any()
                .setValue(FACING, Direction.NORTH)
                .setValue(STAGE, t == Type.CUSHION ? 4 : 0)
                .setValue(COUPLE, true));
    }

    public Type getGangwayType() {
        return type;
    }

    @Override
    protected void createBlockStateDefinition(StateDefinition.Builder<Block, BlockState> b) {
        b.add(FACING, STAGE, COUPLE);
    }

    @Override
    public BlockState getStateForPlacement(BlockPlaceContext ctx) {
        return this.defaultBlockState().setValue(FACING, ctx.getHorizontalDirection().getOpposite());
    }

    @Override
    protected VoxelShape getCollisionShape(BlockState state, BlockGetter level, BlockPos pos, CollisionContext ctx) {
        return Shapes.empty();
    }

    @Override
    protected VoxelShape getShape(BlockState state, BlockGetter level, BlockPos pos, CollisionContext ctx) {
        return Block.box(0, 0, 0, 16, 32, 16);
    }

    @Override
    public BlockEntity newBlockEntity(BlockPos pos, BlockState state) {
        return new GangwayBlockEntity(pos, state);
    }

    @Override
    public boolean isRandomlyTicking(BlockState s) {
        return true;
    }

    @Override
    protected void randomTick(BlockState s, ServerLevel l, BlockPos p, RandomSource r) {
        int v = s.getValue(STAGE);
        if (type == Type.CUSHION && v > 0) {
            l.setBlock(p, s.setValue(STAGE, v - 1), 3);
        } else if (type != Type.CUSHION && v < 4) {
            l.setBlock(p, s.setValue(STAGE, v + 1), 3);
        }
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

    @Override
    public void appendHoverText(ItemStack stack, Item.TooltipContext ctx, List<Component> tooltip, TooltipFlag flag) {
        switch (type) {
            case BELLOWS -> tooltip.add(Component.literal("§7Герметичная гармошка: стыкуется с встречным переходом (до 4 блоков)."));
            case CUSHION -> tooltip.add(Component.literal("§7Мягкое суфле: накачивается баллоном в левой руке, стыкуется с встречным переходом."));
            case COUPLING -> tooltip.add(Component.literal("§7Силовой переход 2-в-1: заменяет автосцепку, стыкуется на поворотах."));
            case METAL -> tooltip.add(Component.literal("§7Стальной переход: Shift+ПКМ меняет режим сцепки, ржавеет от времени."));
        }
    }
}
""")

wf(f"{PKG}/client/GangwayRenderer.java", """
package com.filin.create_gangways.client;

import com.filin.create_gangways.block.GangwayBlock;
import com.filin.create_gangways.block.GangwayBlockEntity;
import com.mojang.blaze3d.vertex.PoseStack;
import net.minecraft.client.Minecraft;
import net.minecraft.client.renderer.MultiBufferSource;
import net.minecraft.client.renderer.blockentity.BlockEntityRenderer;
import net.minecraft.client.renderer.blockentity.BlockEntityRendererProvider;
import net.minecraft.core.BlockPos;
import net.minecraft.core.Direction;
import net.minecraft.world.level.Level;
import net.minecraft.world.level.block.state.BlockState;

public class GangwayRenderer implements BlockEntityRenderer<GangwayBlockEntity> {
    public GangwayRenderer(BlockEntityRendererProvider.Context ctx) {}

    @Override
    public void render(GangwayBlockEntity be, float partialTick, PoseStack pose, MultiBufferSource buf, int light, int overlay) {
        Level level = be.getLevel();
        if (level == null) return;
        BlockState state = be.getBlockState();
        if (!(state.getBlock() instanceof GangwayBlock)) return;
        Direction dir = state.getValue(GangwayBlock.FACING);
        BlockPos pos = be.getBlockPos();

        int gap = -1;
        for (int i = 1; i <= 4; i++) {
            BlockState other = level.getBlockState(pos.relative(dir, i));
            if (other.getBlock() instanceof GangwayBlock && other.getValue(GangwayBlock.FACING) == dir.getOpposite()) {
                gap = i;
                break;
            }
        }
        if (gap <= 1) return;

        pose.pushPose();
        for (int step = 1; step < gap; step++) {
            pose.pushPose();
            pose.translate(dir.getStepX() * step, 0, dir.getStepZ() * step);
            Minecraft.getInstance().getBlockRenderer().renderSingleBlock(state, pose, buf, light, overlay);
            pose.popPose();
        }
        pose.popPose();
    }
}
""")

wf(f"{PKG}/client/ClientEvents.java", """
package com.filin.create_gangways.client;

import com.filin.create_gangways.CreateGangwaysMod;
import net.minecraft.client.gui.GuiGraphics;
import net.minecraft.client.gui.screens.inventory.CreativeModeInventoryScreen;
import net.minecraft.world.item.CreativeModeTab;
import net.neoforged.api.distmarker.Dist;
import net.neoforged.bus.api.SubscribeEvent;
import net.neoforged.fml.common.EventBusSubscriber;
import net.neoforged.neoforge.client.event.EntityRenderersEvent;
import net.neoforged.neoforge.client.event.ScreenEvent;
import java.lang.reflect.Field;

@EventBusSubscriber(modid = CreateGangwaysMod.MODID, bus = EventBusSubscriber.Bus.MOD, value = Dist.CLIENT)
public class ClientEvents {
    @SubscribeEvent
    public static void registerRenderers(EntityRenderersEvent.RegisterRenderers event) {
        event.registerBlockEntityRenderer(CreateGangwaysMod.GANGWAY_BE.get(), GangwayRenderer::new);
    }

    @EventBusSubscriber(modid = CreateGangwaysMod.MODID, bus = EventBusSubscriber.Bus.GAME, value = Dist.CLIENT)
    public static class GameEvents {
        private static Field selectedTabField;

        private static boolean isOurTab(CreativeModeInventoryScreen screen) {
            try {
                if (selectedTabField == null) {
                    for (Field f : CreativeModeInventoryScreen.class.getDeclaredFields()) {
                        if (f.getType() == CreativeModeTab.class) {
                            f.setAccessible(true);
                            selectedTabField = f;
                            break;
                        }
                    }
                }
                return selectedTabField != null && selectedTabField.get(screen) == CreateGangwaysMod.TAB.get();
            } catch (Throwable t) {
                return false;
            }
        }

        @SubscribeEvent
        public static void onRenderCreative(ScreenEvent.Render.Post event) {
            if (!(event.getScreen() instanceof CreativeModeInventoryScreen screen)) return;
            if (!isOurTab(screen)) return;

            GuiGraphics gg = event.getGuiGraphics();
            int left = (screen.width - 195) / 2 + 8;
            int top = (screen.height - 136) / 2 + 17;
            int w = 162;
            int h = 18;
            boolean hover = event.getMouseX() >= left && event.getMouseX() <= left + w && event.getMouseY() >= top && event.getMouseY() <= top + h;
            int stretch = hover ? 16 : 6;

            gg.fill(left, top, left + w, top + h, 0xFF1A2838);
            gg.fill(left, top + 14, left + w, top + h, 0xFF3E4652);
            gg.fill(left + 6, top + 4, left + 16, top + 14, 0xFFB8382E);
            gg.fill(left + 9, top + 2, left + 13, top + 4, 0xFFE2A83A);

            long t = System.currentTimeMillis() / 120L;
            for (int i = 0; i < 6; i++) {
                int lx = left + 20 + ((i * 27 + (int)(t % 130)) % 130);
                int ly = top + 2 + ((i * 5 + (int)(t / 2 % 11)) % 11);
                gg.fill(lx, ly, lx + 2, ly + 2, 0xFFD97E28);
            }

            int c1x = left + 52 - (stretch / 2);
            int c2x = left + 82 + (stretch / 2);
            gg.fill(c1x, top + 4, c1x + 26, top + 13, 0xFF2D5E8E);
            gg.fill(c2x, top + 4, c2x + 26, top + 13, 0xFF2D5E8E);
            gg.fill(c1x + 26, top + 5, c2x, top + 12, 0xFF4C525C);
            for (int fx = c1x + 27; fx < c2x - 1; fx += 3) {
                gg.fill(fx, top + 5, fx + 1, top + 12, 0xFF1E2228);
            }
        }
    }
}
""")

wf(f"{PKG}/CreateGangwaysMod.java", """
package com.filin.create_gangways;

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

@Mod(CreateGangwaysMod.MODID)
public class CreateGangwaysMod {
    public static final String MODID = "create_gangways";
    public static final DeferredRegister.Blocks BLOCKS = DeferredRegister.createBlocks(MODID);
    public static final DeferredRegister.Items ITEMS = DeferredRegister.createItems(MODID);
    public static final DeferredRegister<BlockEntityType<?>> BE_TYPES = DeferredRegister.create(Registries.BLOCK_ENTITY_TYPE, MODID);
    public static final DeferredRegister<CreativeModeTab> TABS = DeferredRegister.create(Registries.CREATIVE_MODE_TAB, MODID);

    public static final DeferredBlock<Block> BELLOWS = BLOCKS.register("bellows_gangway", () -> new GangwayBlock(BlockBehaviour.Properties.of().strength(2f).noOcclusion(), GangwayBlock.Type.BELLOWS));
    public static final DeferredItem<BlockItem> BELLOWS_I = ITEMS.registerSimpleBlockItem(BELLOWS);

    public static final DeferredBlock<Block> CUSHION = BLOCKS.register("rubber_cushion_gangway", () -> new GangwayBlock(BlockBehaviour.Properties.of().strength(2.5f).noOcclusion(), GangwayBlock.Type.CUSHION));
    public static final DeferredItem<BlockItem> CUSHION_I = ITEMS.registerSimpleBlockItem(CUSHION);

    public static final DeferredBlock<Block> COUPLING = BLOCKS.register("coupling_gangway", () -> new GangwayBlock(BlockBehaviour.Properties.of().strength(3.5f).noOcclusion(), GangwayBlock.Type.COUPLING));
    public static final DeferredItem<BlockItem> COUPLING_I = ITEMS.registerSimpleBlockItem(COUPLING);

    public static final DeferredBlock<Block> METAL = BLOCKS.register("metal_gangway", () -> new GangwayBlock(BlockBehaviour.Properties.of().strength(5f).noOcclusion(), GangwayBlock.Type.METAL));
    public static final DeferredItem<BlockItem> METAL_I = ITEMS.registerSimpleBlockItem(METAL);

    public static final DeferredBlock<Block> BROKEN = BLOCKS.register("broken_rusted_gangway", () -> new FacingBlock(BlockBehaviour.Properties.of().strength(2f).noOcclusion()));
    public static final DeferredItem<BlockItem> BROKEN_I = ITEMS.registerSimpleBlockItem(BROKEN);

    public static final DeferredBlock<Block> COMP = BLOCKS.register("air_compressor", () -> new FacingBlock(BlockBehaviour.Properties.of().strength(4f).noOcclusion()));
    public static final DeferredItem<BlockItem> COMP_I = ITEMS.registerSimpleBlockItem(COMP);

    public static final DeferredBlock<Block> H_AIR = BLOCKS.register("hose_beam_air", () -> new FacingBlock(BlockBehaviour.Properties.of().strength(3f).noOcclusion()));
    public static final DeferredItem<BlockItem> H_AIR_I = ITEMS.registerSimpleBlockItem(H_AIR);

    public static final DeferredBlock<Block> H_VALVE = BLOCKS.register("hose_beam_brake_valve", () -> new FacingBlock(BlockBehaviour.Properties.of().strength(3f).noOcclusion()));
    public static final DeferredItem<BlockItem> H_VALVE_I = ITEMS.registerSimpleBlockItem(H_VALVE);

    public static final DeferredBlock<Block> H_LINE = BLOCKS.register("hose_beam_brake_line", () -> new FacingBlock(BlockBehaviour.Properties.of().strength(3f).noOcclusion()));
    public static final DeferredItem<BlockItem> H_LINE_I = ITEMS.registerSimpleBlockItem(H_LINE);

    public static final DeferredItem<Item> RUBBER_LUBRICANT = ITEMS.register("rubber_lubricant", () -> new Item(new Item.Properties().durability(32)));

    public static final DeferredHolder<BlockEntityType<?>, BlockEntityType<GangwayBlockEntity>> GANGWAY_BE = BE_TYPES.register("gangway_be",
            () -> BlockEntityType.Builder.of(GangwayBlockEntity::new, BELLOWS.get(), CUSHION.get(), COUPLING.get(), METAL.get()).build(null));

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
        BE_TYPES.register(b);
        TABS.register(b);
        b.addListener(this::addToSimulatedTab);
    }

    private void addToSimulatedTab(BuildCreativeModeTabContentsEvent event) {
        String tabName = event.getTab().getDisplayName().getString().toLowerCase();
        if (tabName.contains("simulated") || tabName.contains("aeronautics") || tabName.contains("loconautics")) {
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
print("ALL GENERATED OK!")
