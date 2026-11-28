"""Complete the missing temple projection without changing the facial solve."""

SOURCE = ".runtime/factory-native/sikh552-rider-face-turban-c15-lidproof-dress/scene.blend"
SOURCE_SHA = "c423a7c59c49ad0656512e4e1f8e1de902534d6886065dee032e504a43d7b487"


def smooth(lo, hi, number):
    t = max(0., min(1., (number - lo) / (hi - lo)))
    return t * t * (3. - 2. * t)


def build(out, root, parent, control, h):
    import bpy

    if parent != (root / SOURCE).resolve(strict=True):
        raise ValueError("RIDER_POSTERIOR_SOURCE")
    h.checked(parent, SOURCE_SHA)
    bpy.ops.wm.open_mainfile(filepath=str(parent), load_ui=False, use_scripts=False)
    if control.script_diagnostics(bpy)["blocked_drivers"]:
        raise ValueError("RIDER_POSTERIOR_DRIVER")

    head = bpy.data.objects["Sikh rider head"]
    mesh = head.data
    original_mask = mesh.attributes["Nape finish"]
    pinna_name = "Preserve photographed pinna"
    mesh.attributes.new(pinna_name, "FLOAT", "POINT")
    original_mask = mesh.attributes["Nape finish"]
    pinna_mask = mesh.attributes[pinna_name]
    affected = 0
    for vertex in mesh.vertices:
        x, y, z = vertex.co
        i = vertex.index
        value = original_mask.data[i].value
        posterior = max(value, smooth(-.62, -.24, y))
        affected += posterior > value + .001
        original_mask.data[i].value = posterior
        # Keep the photographic ear where the image is valid. Include the
        # raised pinna; the temporal scalp immediately above it stays filled.
        radius = ((y - .035) / .34) ** 2 + ((z - .075) / .41) ** 2
        pinna_mask.data[i].value = (1. - smooth(.54, 1.0, radius)) * smooth(.70, .84, abs(x))

    tree = mesh.materials[0].node_tree
    marker = next(n for n in tree.nodes if n.type == "ATTRIBUTE" and n.attribute_name == original_mask.name)
    mix = marker.outputs["Fac"].links[0].to_node
    tex = mix.inputs[1].links[0].from_socket
    color = tree.nodes.new("ShaderNodeSeparateColor")
    color.mode = "HSV"
    tree.links.new(tex, color.inputs[0])
    valid = tree.nodes.new("ShaderNodeMapRange")
    valid.interpolation_type = "SMOOTHERSTEP"
    valid.inputs["From Min"].default_value = .17
    valid.inputs["From Max"].default_value = .42
    # The socket identifiers in Blender 5 retain their RGB names even in
    # HSV mode; the second component of HSV is saturation.
    tree.links.new(color.outputs[1], valid.inputs["Value"])
    ear = tree.nodes.new("ShaderNodeAttribute")
    ear.attribute_name = pinna_name
    coverage = tree.nodes.new("ShaderNodeMath")
    coverage.operation = "MULTIPLY"
    tree.links.new(ear.outputs["Fac"], coverage.inputs[0])
    tree.links.new(valid.outputs[0], coverage.inputs[1])
    keep = tree.nodes.new("ShaderNodeMath")
    keep.operation = "SUBTRACT"
    keep.inputs[0].default_value = 1.
    tree.links.new(coverage.outputs[0], keep.inputs[1])
    combined = tree.nodes.new("ShaderNodeMath")
    combined.operation = "MULTIPLY"
    tree.links.new(marker.outputs["Fac"], combined.inputs[0])
    tree.links.new(keep.outputs[0], combined.inputs[1])
    tree.links.new(combined.outputs[0], mix.inputs[0])
    bpy.context.view_layer.update()
    h.report(out, "patch-evidence.json", dict(parent=SOURCE_SHA, changed_surface_weights=affected,
             affected="Skin albedo only. Preserve the original photo on the face and visible pinna."))
    h.report(out, "snapshot.json", h.snapshot(bpy))
    h.report(out, "dependencies.json", control.dependencies(bpy, root))
    h.report(out, "script-diagnostics.json", control.script_diagnostics(bpy))
    bpy.context.preferences.filepaths.save_version = 0
    bpy.ops.wm.save_as_mainfile(filepath=str(out / "scene.blend"), compress=True, check_existing=False)
    return ["scene.blend", "snapshot.json", "dependencies.json", "script-diagnostics.json", "patch-evidence.json"]
