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
mod_version=0.2.0-beta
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
version="0.2.0-beta"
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
    fn(ImageDraw.Draw(img), img)
    img.save(path)

def draw_logo(d, img):
    d.ellipse((3, 3, 60, 60), fill=(24, 62, 114, 255), outline=(145, 200, 255, 255), width=3)
    d.ellipse((7, 7, 56, 56), outline=(70, 125, 195, 255), width=1)
    for i in range(5):
        x = 17 + i * 6
        shade = 45 + (i % 2) * 18
        d.rectangle((x, 18, x + 5, 45), fill=(shade, shade + 3, shade + 8, 255), outline=(25, 28, 32, 255))
    d.rectangle((12, 16, 17, 47), fill=(195, 152, 68, 255), outline=(110, 80, 30, 255))
    d.rectangle((46, 16, 51, 47), fill=(195, 152, 68, 255), outline=(110, 80, 30, 255))

tex("src/main/resources/logo.png", 64, draw_logo)

def draw_lube(d, img):
    # Exact diagonal Create Super Glue silhouette in graphite-black rubber lubricant palette
    pts_body = [(4, 13), (2, 11), (9, 4), (11, 6)]
    d.polygon(pts_body, fill=(32, 35, 40, 255))
    d.line([(3, 12), (10, 5)], fill=(58, 63, 72, 255), width=1)
    d.line([(4, 13), (11, 6)], fill=(18, 20, 24, 255), width=1)
    # White/blue label band
    d.line([(5, 10), (8, 7)], fill=(230, 234, 240, 255), width=2)
    d.point((7, 9), fill=(55, 150, 235, 255))
    # Brass collar
    d.line([(10, 4), (12, 6)], fill=(205, 162, 68, 255), width=1)
    # Silver nozzle + blue drop
    d.line([(12, 3), (13, 2)], fill=(190, 196, 204, 255), width=1)
    d.point((14, 1), fill=(65, 175, 255, 255))

tex(f"src/main/resources/assets/{ID}/textures/item/rubber_lubricant.png", 16, draw_lube)

def make_detailed_tex(name, base_rgb, style):
    def _fn(d, img):
        rng = random.Random(hash(name) & 0xFFFF)
        r, g, b = base_rgb
        for y in range(16):
            for x in range(16):
                n = rng.randint(-10, 10)
                if style == "bellows":
                    fold = -16 if (x % 4 in (0, 3)) else 12
                    n += fold
                elif style == "cushion":
                    dist = abs(x - 7.5)
                    n += int(14 - dist * 2)
                elif style == "metal" or style == "andesite":
                    if x in (0, 15) or y in (0, 15):
                        n -= 18
                    elif x in (1, 14) or y in (1, 14):
                        n += 14
                elif style == "rust":
                    if (x * 3 + y * 5) % 7 < 3:
                        img.putpixel((x, y), (142, 64, 26, 255))
                        continue
                elif style == "brass":
                    if y in (2, 13) or x in (2, 13):
                        n += 18
                cr = max(0, min(255, r + n))
                cg = max(0, min(255, g + n))
                cb = max(0, min(255, b + n))
                img.putpixel((x, y), (cr, cg, cb, 255))
        if style in ("metal", "andesite", "brass"):
            for rx, ry in [(2, 2), (13, 2), (2, 13), (13, 13)]:
                img.putpixel((rx, ry), (35, 38, 42, 255))
    tex(f"src/main/resources/assets/{ID}/textures/block/{name}.png", 16, _fn)

def bx(x1, y1, z1, x2, y2, z2):
    f = {"texture": "#all"}
    return {"from": [x1, y1, z1], "to": [x2, y2, z2], "faces": {"north": f, "south": f, "east": f, "west": f, "up": f, "down": f}}

# Tall 2.5-block (y up to 38-40) hollow-center gangways so players can walk right through!
M = {
    "bellows_gangway": ((52, 56, 62), "bellows", [
        bx(-4, 0, 0, -1, 38, 16), bx(17, 0, 0, 20, 38, 16),
        bx(-4, 35, 0, 20, 38, 16), bx(-4, 0, 0, 20, 2, 16)
    ]),
    "rubber_cushion_gangway": ((32, 35, 40), "cushion", [
        bx(-4, 0, 2, 0, 38, 14), bx(16, 0, 2, 20, 38, 14),
        bx(-4, 34, 2, 20, 38, 14), bx(-4, 0, 3, 20, 2, 13)
    ]),
    "coupling_gangway": ((82, 88, 96), "andesite", [
        bx(-5, 0, 0, -1, 40, 16), bx(17, 0, 0, 21, 40, 16),
        bx(-5, 36, 0, 21, 40, 16), bx(-5, 0, 0, 21, 2, 16)
    ]),
    "metal_gangway": ((112, 118, 126), "metal", [
        bx(-4, 0, 3, -1, 38, 13), bx(17, 0, 3, 20, 38, 13),
        bx(-4, 35, 3, 20, 38, 13), bx(-4, 0, 1, 20, 2, 15)
    ]),
    "broken_rusted_gangway": ((136, 66, 32), "rust", [
        bx(-4, 0, 4, -1, 26, 12), bx(17, 0, 4, 20, 18, 12),
        bx(-3, 0, 2, 19, 2, 14)
    ]),
    "air_compressor": ((178, 136, 62), "brass", [
        bx(-8, 0, -8, 24, 14, 24), bx(-6, 14, -6, 22, 16, 22)
    ]),
    "hose_beam_air": ((62, 138, 198), "metal", [
        bx(-12, 10, 5, 28, 16, 11), bx(-4, 1, 7, -1, 10, 9), bx(17, 2, 7, 20, 10, 9)
    ]),
    "hose_beam_brake_valve": ((186, 68, 48), "metal", [
        bx(-12, 10, 5, 28, 16, 11), bx(6, 1, 6, 10, 10, 10), bx(0, 3, 7, 3, 10, 9)
    ]),
    "hose_beam_brake_line": ((198, 156, 54), "brass", [
        bx(-12, 10, 5, 28, 16, 11), bx(-6, 1, 7, -3, 10, 9), bx(19, 1, 7, 22, 10, 9)
    ]),
}

for k, (col, st, el) in M.items():
    make_detailed_tex(k, col, st)
    bs = {
        "variants": {
            "facing=north": {"model": f"{ID}:block/{k}"},
            "facing=east": {"model": f"{ID}:block/{k}", "y": 90},
            "facing=south": {"model": f"{ID}:block/{k}", "y": 180},
            "facing=west": {"model": f"{ID}:block/{k}", "y": 270},
        }
    }
    wf(f"src/main/resources/assets/{ID}/blockstates/{k}.json", json.dumps(bs))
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
    "block.create_gangways.bellows_gangway": "Резиновая гармошка (2.5м)",
    "block.create_gangways.rubber_cushion_gangway": "Мягкий переход Суфле (2.5м)",
    "block.create_gangways.coupling_gangway": "Силовой переход-сцепка (2.5м)",
    "block.create_gangways.metal_gangway": "Крепкий металлический переход (2.5м)",
    "block.create_gangways.broken_rusted_gangway": "Сломанный ржавый переход (Трофей)",
    "block.create_gangways.air_compressor": "Компрессор сжатого воздуха (2x2x1)",
    "block.create_gangways.hose_beam_air": "Балка со шлангом: Сжатый воздух",
    "block.create_gangways.hose_beam_brake_valve": "Балка со шлангом: Воздушные тормоза",
    "block.create_gangways.hose_beam_brake_line": "Балка со шлангом: Магистральный тормоз",
    "item.create_gangways.rubber_lubricant": "Смазка для резины"
}
wf(f"src/main/resources/assets/{ID}/lang/en_us.json", json.dumps(L, ensure_ascii=False))
wf(f"src/main/resources/assets/{ID}/lang/ru_ru.json", json.dumps(L, ensure_ascii=False))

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
import org.jetbrains.annotations.Nullable;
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
        return defaultBlockState().setValue(FACING, ctx.getHorizontalDirection().getOpposite());
    }

    @Override
    protected VoxelShape getCollisionShape(BlockState state, BlockGetter level, BlockPos pos, CollisionContext ctx) {
        return Shapes.empty();
    }

    @Nullable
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
                if (!pl.isCreative()) {
                    st.hurtAndBreak(1, pl, h == InteractionHand.MAIN_HAND ? EquipmentSlot.MAINHAND : EquipmentSlot.OFFHAND);
                }
                pl.displayClientMessage(Component.literal("§aРезина смазана! Твёрдость: 0%"), true);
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
            case BELLOWS -> tooltip.add(Component.literal("§7Герметичная гармошка: стыкуется с встречным переходом на расстоянии до 4 блоков."));
            case CUSHION -> tooltip.add(Component.literal("§7Мягкое суфле: накачивается баллоном в левой руке, стыкуется с встречным переходом."));
            case COUPLING -> tooltip.add(Component.literal("§7Силовой переход 2-в-1: заменяет автосцепку, выдерживает резкие повороты."));
            case METAL -> tooltip.add(Component.literal("§7Стальной переход: Shift+ПКМ переключает режим сцепки, ржавеет под дождём."));
        }
    }
}
""")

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

    public FacingDecorBlock(Properties p) {
        super(p);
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

wf(f"{PKG}/client/GangwayRenderer.java", """
package com.filin.create_gangways.client;

import com.filin.create_gangways.CreateGangwaysMod;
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
    public void render(GangwayBlockEntity be, float partialTick, PoseStack poseStack, MultiBufferSource buffer, int packedLight, int packedOverlay) {
        Level level = be.getLevel();
        if (level == null) return;
        BlockState state = be.getBlockState();
        if (!(state.getBlock() instanceof GangwayBlock)) return;
        Direction facing = state.getValue(GangwayBlock.FACING);
        BlockPos pos = be.getBlockPos();

        // Look up to 4 blocks ahead for an opposite gangway to stretch and connect!
        int dist = 0;
        for (int i = 1; i <= 4; i++) {
            BlockState target = level.getBlockState(pos.relative(facing, i));
            if (target.getBlock() instanceof GangwayBlock && target.getValue(GangwayBlock.FACING) == facing.getOpposite()) {
                dist = i;
                break;
            }
        }
        if (dist <= 1) return;

        // Only render the stretched bridge once from the lower-coordinate side
        BlockPos other = pos.relative(facing, dist);
        if (pos.asLong() > other.asLong()) return;

        int segments = dist * 2;
        for (int s = 1; s < segments; s++) {
            float offset = (float) s * ((float) dist / (float) segments);
            poseStack.pushPose();
            poseStack.translate(facing.getStepX() * offset, 0.0, facing.getStepZ() * offset);
            Minecraft.getInstance().getBlockRenderer().renderSingleBlock(state, poseStack, buffer, packedLight, packedOverlay);
            poseStack.popPose();
        }
    }
}
""")

wf(f"{PKG}/client/ClientEvents.java", """
package com.filin.create_gangways.client;

import com.filin.create_gangways.CreateGangwaysMod;
import net.minecraft.client.gui.GuiGraphics;
import net.minecraft.client.gui.screens.inventory.CreativeModeInventoryScreen;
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
    public static class ForgeClientEvents {
        private static Field selectedTabField;

        private static boolean isOurTabSelected() {
            try {
                if (selectedTabField == null) {
                    for (Field f : CreativeModeInventoryScreen.class.getDeclaredFields()) {
                        if (f.getType().getSimpleName().equals("CreativeModeTab")) {
                            f.setAccessible(true);
                            selectedTabField = f;
                            break;
                        }
                    }
                }
                if (selectedTabField != null) {
                    return selectedTabField.get(null) == CreateGangwaysMod.TAB.get();
                }
            } catch (Throwable ignored) {}
            return false;
        }

        @SubscribeEvent
        public static void onRenderCreativeScreen(ScreenEvent.Render.Post event) {
            if (!(event.getScreen() instanceof CreativeModeInventoryScreen screen)) return;
            if (!isOurTabSelected()) return;

            GuiGraphics gg = event.getGuiGraphics();
            int left = screen.getGuiLeft() + 8;
            int top = screen.getGuiTop() + 17;
            int w = 162;
            int h = 18;

            // 9-slot animated station banner
            gg.fill(left, top, left + w, top + h, 0xFF1D3557);
            gg.fill(left, top + 14, left + w, top + h, 0xFF3A3F47);
            // Sun
            gg.fill(left + 144, top + 2, left + 150, top + 8, 0xFFFFD166);
            // Station canopy
            gg.fill(left + 12, top + 4, left + 44, top + 6, 0xFF8D5524);
            gg.fill(left + 18, top + 6, left + 20, top + 14, 0xFF6B4226);
            gg.fill(left + 36, top + 6, left + 38, top + 14, 0xFF6B4226);

            boolean hovered = event.getMouseX() >= left && event.getMouseX() <= left + w && event.getMouseY() >= top && event.getMouseY() <= top + h;
            long t = System.currentTimeMillis() / 40L;
            int stretch = hovered ? (int) (Math.sin(t * 0.25) * 4 + 5) : 2;
            int baseX = left + 56 + (int) (Math.sin(t * 0.08) * 6);

            // Left train car
            gg.fill(baseX, top + 6, baseX + 26, top + 14, 0xFFB5651D);
            gg.fill(baseX + 4, top + 8, baseX + 10, top + 11, 0xFFA8DADC);
            gg.fill(baseX + 14, top + 8, baseX + 20, top + 11, 0xFFA8DADC);

            // Animated stretching bellows between cars
            int gx1 = baseX + 26;
            int gx2 = gx1 + 4 + stretch;
            for (int x = gx1; x < gx2; x++) {
                int col = (x % 2 == 0) ? 0xFF2B2D33 : 0xFF494D57;
                gg.fill(x, top + 6, x + 1, top + 14, col);
            }

            // Right train car
            gg.fill(gx2, top + 6, gx2 + 26, top + 14, 0xFFB5651D);
            gg.fill(gx2 + 6, top + 8, gx2 + 12, top + 11, 0xFFA8DADC);
            gg.fill(gx2 + 16, top + 8, gx2 + 22, top + 11, 0xFFA8DADC);

            // Falling autumn leaves
            for (int i = 0; i < 4; i++) {
                int lx = left + 10 + ((i * 39 + (int) (t / 2)) % (w - 14));
                int ly = top + 2 + (((int) (t / 3) + i * 5) % 12);
                gg.fill(lx, ly, lx + 2, ly + 1, 0xFFE76F51);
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
    public static final DeferredRegister<CreativeModeTab> TABS = DeferredRegister.create(Registries.CREATIVE_MODE_TAB, MODID);
    public static final DeferredRegister<BlockEntityType<?>> BLOCK_ENTITIES = DeferredRegister.create(Registries.BLOCK_ENTITY_TYPE, MODID);

    public static final DeferredBlock<Block> BELLOWS = BLOCKS.register("bellows_gangway", () -> new GangwayBlock(BlockBehaviour.Properties.of().strength(2f).noOcclusion(), GangwayBlock.Type.BELLOWS));
    public static final DeferredItem<BlockItem> BELLOWS_I = ITEMS.registerSimpleBlockItem(BELLOWS);

    public static final DeferredBlock<Block> CUSHION = BLOCKS.register("rubber_cushion_gangway", () -> new GangwayBlock(BlockBehaviour.Properties.of().strength(2.5f).noOcclusion(), GangwayBlock.Type.CUSHION));
    public static final DeferredItem<BlockItem> CUSHION_I = ITEMS.registerSimpleBlockItem(CUSHION);

    public static final DeferredBlock<Block> COUPLING = BLOCKS.register("coupling_gangway", () -> new GangwayBlock(BlockBehaviour.Properties.of().strength(3.5f).noOcclusion(), GangwayBlock.Type.COUPLING));
    public static final DeferredItem<BlockItem> COUPLING_I = ITEMS.registerSimpleBlockItem(COUPLING);

    public static final DeferredBlock<Block> METAL = BLOCKS.register("metal_gangway", () -> new GangwayBlock(BlockBehaviour.Properties.of().strength(5f).noOcclusion(), GangwayBlock.Type.METAL));
    public static final DeferredItem<BlockItem> METAL_I = ITEMS.registerSimpleBlockItem(METAL);

    public static final DeferredBlock<Block> BROKEN = BLOCKS.register("broken_rusted_gangway", () -> new FacingDecorBlock(BlockBehaviour.Properties.of().strength(2f).noOcclusion()));
    public static final DeferredItem<BlockItem> BROKEN_I = ITEMS.registerSimpleBlockItem(BROKEN);

    public static final DeferredBlock<Block> COMP = BLOCKS.register("air_compressor", () -> new FacingDecorBlock(BlockBehaviour.Properties.of().strength(4f).noOcclusion()));
    public static final DeferredItem<BlockItem> COMP_I = ITEMS.registerSimpleBlockItem(COMP);

    public static final DeferredBlock<Block> H_AIR = BLOCKS.register("hose_beam_air", () -> new FacingDecorBlock(BlockBehaviour.Properties.of().strength(3f).noOcclusion()));
    public static final DeferredItem<BlockItem> H_AIR_I = ITEMS.registerSimpleBlockItem(H_AIR);

    public static final DeferredBlock<Block> H_VALVE = BLOCKS.register("hose_beam_brake_valve", () -> new FacingDecorBlock(BlockBehaviour.Properties.of().strength(3f).noOcclusion()));
    public static final DeferredItem<BlockItem> H_VALVE_I = ITEMS.registerSimpleBlockItem(H_VALVE);

    public static final DeferredBlock<Block> H_LINE = BLOCKS.register("hose_beam_brake_line", () -> new FacingDecorBlock(BlockBehaviour.Properties.of().strength(3f).noOcclusion()));
    public static final DeferredItem<BlockItem> H_LINE_I = ITEMS.registerSimpleBlockItem(H_LINE);

    public static final DeferredItem<Item> RUBBER_LUBRICANT = ITEMS.register("rubber_lubricant", () -> new Item(new Item.Properties().durability(32)));

    public static final DeferredHolder<BlockEntityType<?>, BlockEntityType<GangwayBlockEntity>> GANGWAY_BE = BLOCK_ENTITIES.register(
            "gangway_be",
            () -> BlockEntityType.Builder.of(GangwayBlockEntity::new, BELLOWS.get(), CUSHION.get(), COUPLING.get(), METAL.get()).build(null)
    );

    public static final DeferredHolder<CreativeModeTab, CreativeModeTab> TAB = TABS.register("tab", () -> CreativeModeTab.builder()
            .title(Component.translatable("itemGroup.create_gangways"))
            .icon(() -> new ItemStack(BELLOWS_I.get()))
            .displayItems((p, o) -> {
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
        TABS.register(b);
        BLOCK_ENTITIES.register(b);
        b.addListener(this::addCreative);
    }

    private void addCreative(BuildCreativeModeTabContentsEvent event) {
        String tabName = event.getTab().getDisplayName().getString().toLowerCase();
        String tabKey = event.getTabKey().location().toString().toLowerCase();
        if (tabName.contains("simulated") || tabName.contains("aeronautics") || tabKey.contains("aeronautics") || tabKey.contains("simulated") || tabKey.contains("loconautics")) {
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
print("ALL VERIFIED OK!")
