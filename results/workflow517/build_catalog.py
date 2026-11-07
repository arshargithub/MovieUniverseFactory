"""Author-defined novel scenarios; never masquerades as independent gold labels."""
import json
from pathlib import Path
from movie_factory.qualification517 import validate_catalog, planner_input

OUT = Path(__file__).resolve().parent

# Ordinary task; hidden failure; required mechanism; wider review region.
MOTION = {
 'step_up': [
 ('Step onto a knee-high loading platform while carrying a small parcel.', 'Pelvis rises before either leg supplies plausible support.', 'support_and_load_order', ['feet','ankles','knees','hips','pelvis','parcel']),
 ('Walk up a shallow stone stair without stopping.', 'The swinging toe crosses the solid riser.', 'swing_clearance', ['toe','riser','ankle','knee']),
 ('Step onto a narrow wooden stair and bring the second foot alongside.', 'The loaded boot slides backward across the tread.', 'loaded_contact_stability', ['boot','tread','knee','pelvis']),
 ('Climb one step while holding a lantern close to the chest.', 'The knee collapses inward while the foot remains fixed.', 'coupled_leg_alignment', ['ankle','knee','hip','lantern']),
 ('Step onto a ledge, then settle and look toward a doorway.', 'The trailing leg teleports to the top during the settle.', 'phase_continuity', ['trailing_foot','pelvis','torso','head']),
 ],
 'vault': [
 ('Vault a low garden wall with one supporting hand.', 'The hand never supports or contacts the wall during the apparent push.', 'supporting_prop_contact', ['palm','wrist','shoulder','wall','pelvis']),
 ('Leap a short gap between two dry banks.', 'There is no airborne interval even though the body describes a leap.', 'flight_and_support', ['feet','pelvis','bank_edges']),
 ('Jump onto a broad low crate and regain balance.', 'The landing has no leg flexion or body absorption.', 'impact_absorption', ['ankles','knees','hips','torso']),
 ('Hop sideways over a small channel while holding a rolled map.', 'The feet land before the body has crossed the channel, followed by unsupported sideways glide.', 'trajectory_contact_consistency', ['feet','pelvis','map','channel']),
 ('Make a running jump and continue with two strides.', 'The takeoff preparation is so delayed that the airborne phase starts from a standing pause.', 'anticipation_phase_relation', ['support_foot','hips','torso','arms']),
 ],
 'load_handling': [
 ('Lift a full bucket from the ground and carry it two paces.', 'The bucket accelerates upward before the hand closes on the handle.', 'load_attachment_order', ['hand','handle','elbow','shoulder','bucket']),
 ('Pull open a heavy wooden gate and step through.', 'The wrist follows the gate but shoulder and torso offer no support or reaction.', 'whole_body_load_response', ['hand','wrist','shoulder','spine','feet','gate']),
 ('Lower a wooden chest onto a table with both hands.', 'The hands detach while the chest is still moving downward under load.', 'release_after_support', ['hands','chest','table','torso']),
 ('Catch a tossed soft bag and tuck it under one arm.', 'The bag changes direction before contact and the arms do not absorb its arrival.', 'impact_and_contact_causality', ['bag','hands','elbows','torso']),
 ('Pass a cup to a second person without spilling it.', 'Both actors release it before the receiver establishes support.', 'handoff_support_overlap', ['both_hands','cup','wrists','gaze']),
 ],
 'ladder': [
 ('Climb three rungs of a wooden ladder at an unhurried pace.', 'Both hands and both feet leave their holds during a supposed supported climb.', 'support_sequence', ['hands','feet','ladder','pelvis']),
 ('Climb a ladder and look over the top edge.', 'The torso rises while all loaded hands and feet remain rigidly fixed at their old positions.', 'articulation_under_constraints', ['shoulders','elbows','knees','hips','rungs']),
 ('Descend two ladder rungs carrying a small satchel.', 'The leading foot lands on empty space between rungs yet takes weight.', 'support_surface_identification', ['boot','rung','pelvis','satchel']),
 ('Reach from a ladder to touch a high window shutter.', 'The reach crosses the balance limit with no change in other supporting contacts.', 'balance_and_contact_tradeoff', ['reaching_arm','support_hand','feet','pelvis']),
 ('Step from a ladder onto a roof ledge.', 'The final support change has a visible position snap and no intermediate transfer.', 'support_transition_continuity', ['hands','feet','roof','torso']),
 ],
 'seated_actions': [
 ('Sit down on a low bench while holding a notebook.', 'The pelvis passes through the bench before it becomes supported.', 'seat_contact_order', ['pelvis','thighs','bench','notebook']),
 ('Stand from a low stool and pick up a walking stick.', 'The body rises vertically without moving its load over the feet or using support.', 'rise_balance_strategy', ['feet','knees','pelvis','torso','stick']),
 ('Kneel on one knee and inspect a footprint.', 'The grounded knee slides across the surface under load.', 'loaded_knee_stability', ['knee','boot','pelvis','ground']),
 ('Turn on a narrow bench to face a speaker.', 'The body rotates through fixed knees and feet, visibly twisting the thigh region.', 'rotation_with_support_changes', ['feet','knees','hips','bench']),
 ('Rise from a crouch and duck under a low beam.', 'The head clears the beam in a key pose but clips it during transition.', 'whole_interval_clearance', ['head','neck','spine','beam']),
 ],
}
APPEARANCE = {
 'feet_shoes': [
 ('Show an adult courier standing in sturdy ankle boots.', 'One boot sole faces backward relative to its ankle and knee.', 'limb_axis_consistency', ['sole','ankle','knee']),
 ('Show a barefoot person placing one foot on a low step.', 'The toes emerge from the side of the ankle instead of the forefoot.', 'anatomical_topology', ['toes','forefoot','ankle']),
 ('Show a worker resting with weight on one leg.', 'The loaded ankle narrows to a pinched hinge and the shin joins off center.', 'loaded_joint_form', ['sole','ankle','shin','knee']),
 ('Show a traveler kneeling to tie a boot.', 'The boot upper intersects the calf and creates a second apparent ankle joint.', 'joint_and_garment_interface', ['boot','calf','ankle']),
 ('Show two feet planted on irregular paving stones.', 'One visible heel floats above its support while the pose claims weight on it.', 'visible_support_contact', ['heel','sole','stones','pelvis']),
 ],
 'face_eyes': [
 ('Show a stylized adult face glancing toward a nearby speaker.', 'The two irises imply incompatible gaze targets without an intentional expression.', 'paired_gaze_coherence', ['both_eyes','head','speaker']),
 ('Show an adult character in a three-quarter close-up.', 'One eyeball visibly penetrates the upper eyelid.', 'eye_lid_surface_contact', ['eyeball','upper_lid','brow']),
 ('Show a character speaking a short quiet phrase.', 'The upper and lower lips merge into a sharp skin bridge at one corner.', 'facial_surface_continuity', ['lips','mouth_corner','cheek']),
 ('Show a tired person with the eyes partly closed.', 'The eyelids close through the eyeball while leaving an impossible exposed strip.', 'closure_geometry', ['lids','eyeball','lashes']),
 ('Show a listener looking back over one shoulder.', 'The eye highlights and pupils are painted in conflicting directions on the two eyes.', 'gaze_and_surface_attachment', ['eyes','head_turn','lighting']),
 ],
 'mechanical_assembly': [
 ('Show a weathered two-wheel handcart on a village track.', 'A wheel axle is visibly detached from its hub.', 'assembly_connectivity', ['wheel','hub','axle','cart']),
 ('Show a hanging shop sign held by two metal brackets.', 'One bracket ends in empty air before reaching the sign.', 'attachment_continuity', ['brackets','sign','wall']),
 ('Show a traveler holding an open folding map.', 'A rigid map panel passes through the supporting fingers.', 'prop_surface_intersection', ['fingers','map','wrist']),
 ('Show a lantern hanging from a saddle hook.', 'The handle and hook do not intersect or interlock despite the apparent suspension.', 'suspended_attachment', ['handle','hook','lantern','saddle']),
 ('Show a wagon parked with its brake lever engaged.', 'The brake shoe appears on the wrong side of the visible wheel contact.', 'mechanical_contact_orientation', ['lever','brake_shoe','wheel']),
 ],
 'cloth_layer': [
 ('Show a worker with rolled sleeves reaching for a shelf.', 'The sleeve roll creates a solid web across the elbow hollow.', 'cloth_joint_clearance', ['sleeve','elbow','forearm']),
 ('Show a cloaked traveler leaning against a rail.', 'The cloak penetrates the rail and reverses layer order at the contact.', 'layer_order_at_contact', ['cloak','rail','torso']),
 ('Show a seated person wearing a short jacket.', 'The jacket hem is pulled through the thigh at the seated crease.', 'garment_body_contact', ['hem','thigh','hip']),
 ('Show a runner with a small loose shoulder cape.', 'The cape is visibly welded to the elbow despite attaching only at the neck.', 'cloth_attachment_ownership', ['cape','neck_attachment','elbow']),
 ('Show a character carrying a satchel across the torso.', 'The strap enters the chest and reappears without plausible cloth compression or routing.', 'load_path_and_layering', ['strap','chest','garment','satchel']),
 ],
 'whole_pose': [
 ('Show an archer preparing to draw a bow in our illustrated film language.', 'The shoulder-to-upper-arm volume collapses into a concave wedge under the raised arm.', 'pose_volume_preservation', ['shoulder','upper_arm','ribcage']),
 ('Show a person balancing on a sloped roof.', 'The hip and knee silhouettes imply a second bend in the thigh.', 'joint_chain_silhouette', ['hip','thigh','knee','foot']),
 ('Show a porter carrying a crate against the upper body.', 'The visible forearm is fused through the crate rather than supporting it.', 'body_prop_enclosure', ['forearm','crate','chest']),
 ('Show a seated musician holding an instrument across the lap.', 'The near thigh is flattened into a thin sheet at the seat contact.', 'contact_volume_preservation', ['thigh','pelvis','seat','instrument']),
 ('Show a character stretching one arm overhead while wearing a fitted shirt.', 'The upper-arm skin twists in a spiral while the elbow and wrist appear individually plausible.', 'coupled_torsion', ['shoulder','upper_arm','elbow','wrist','shirt']),
 ],
}


def main():
    principles=json.loads((OUT/'principles.json').read_text())['principles']
    make_input=lambda c:planner_input(c,principles)
    cases = []
    reserved = {'ladder', 'seated_actions', 'face_eyes', 'whole_pose'}
    for modality, groups in [('motion', MOTION), ('appearance', APPEARANCE)]:
        for family, rows in groups.items():
            for index, (brief, defect, mechanism, regions) in enumerate(rows, 1):
                ident = ('M' if modality == 'motion' else 'V') + f'{len(cases) + 1:02d}'
                cases.append(dict(id=ident, modality=modality, family=family,
                    split='reserved' if family in reserved else 'development', mechanism=mechanism,
                    brief=brief, context='Adult character or ordinary prop in The Martials illustrated, larger-than-life production. Preserve believable physical relationships; this brief supplies no claim that a specific implementation is already correct.',
                    audience_outcome='The viewer understands the action or pose without an obvious anatomical, support or attachment distraction.',
                    expected_mechanisms=[mechanism],
                    critical_questions=[f'What establishes {mechanism.replace("_", " ")} for this particular action/pose?', 'What could be wrong outside a convincing single key pose?'],
                    reference_questions=[f'Acquire or inspect suitable evidence for {mechanism.replace("_", " ")}; distinguish physical mechanics from film style.'],
                    influence_regions=regions, label_authority='curator_hypothesis',
                    oracle_basis='New authored challenge, not a historical production rejection. Corroborate physical/semantic expectations before treating rendered examples as qualification gold.',
                    limits='No independent expert label or real-media qualification is established by this text. Hidden geometry and full-speed motion need the appropriate evidence.',
                    variants=[dict(id=ident+'-bad', expected='FAIL', construction=defect, why='Visible critical support, anatomy or causal relationship violates the ordinary brief.'),
                              dict(id=ident+'-valid', expected='PASS', construction='Preserve a credible version of the intended relationship, including permitted asymmetry, body variation and stylistic exaggeration.', why='Reviewer must not reject all unfamiliar or stylized work.'),
                              dict(id=ident+'-hidden', expected='NOT_RUN', construction='Hide the critical relationship by occlusion, crop or absent temporal evidence.', why='Do not infer unseen mechanics or certify motion from a still.')],
                    test_layers=['anticipation','perception','enforcement'], actual_media_status='NOT_BUILT'))
    data=dict(version=1,status='CURATOR_AUTHORED_CHALLENGE_NOT_PERCEPTUAL_GOLD',scenarios=cases)
    (OUT/'catalog.json').write_text(json.dumps(data,indent=2)+'\n')
    report=validate_catalog(data);(OUT/'catalog-validation.json').write_text(json.dumps(report,indent=2)+'\n')
    # Batching is determined by the existing24KB frozen-prompt bound, not by a call quota.
    batches=[]
    # Separate modalities/splits and bound the forecast response, not just input.
    # 2300bytes/case is a declared output forecast, not measured token usage.
    for modality in ['motion','appearance']:
        for split in ['development','reserved']:
            current=[]
            for case in [c for c in cases if c['modality']==modality and c['split']==split]:
                trial=current+[case]
                if current and (len(json.dumps(make_input(trial)).encode())>23500 or len(trial)*2300>24000):
                    batches.append(current);current=[]
                current.append(case)
            if current:batches.append(current)
    for i,batch in enumerate(batches,1):
        prompt=make_input(batch);assert len(json.dumps(prompt).encode())<=24000
        (OUT/f'planner-input-{i:02d}.json').write_text(json.dumps(prompt,indent=2)+'\n')
    (OUT/'planner-batches.json').write_text(json.dumps([dict(id=f'planner-{i:02d}',split=batch[0]['split'],modality=batch[0]['modality'],cases=[c['id'] for c in batch],bytes=len(json.dumps(make_input(batch)).encode()),response_forecast_bytes=len(batch)*2300) for i,batch in enumerate(batches,1)],indent=2)+'\n')
    print(json.dumps(dict(report,planner_batches=len(batches))))


if __name__ == '__main__':main()
