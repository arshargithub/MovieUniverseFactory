"""Narrow Aleph2 trial adapter. Host reference_acquisition owns paid admission.

No automatic generation retries, uploads SDK, new dependency or native authoring.
Requests use bounded inline media; signed outputs stay in private runtime files.
"""
from __future__ import annotations

import base64
import json
import math
import os
from pathlib import Path
import re
import subprocess
import uuid

import httpx

from .. import production_knowledge as pk
from ..review_control import binding
from ..telemetry import utc_now
from .runway_provider import RunwayError, RunwayProvider, load_runway_key, save_json


class RunwayEditProvider(RunwayProvider):
    """submit is deliberately disabled: use dispatch_video(..., provider.edit)."""

    def __init__(self, root, output, *, client=None):
        self.root = Path(root).resolve()
        self.output = Path(output).resolve()
        if not self.output.is_relative_to(self.root):
            raise RunwayError("Output must be inside the project")
        self.output.mkdir(parents=True, exist_ok=True)
        if client is None:
            key = load_runway_key(self.root)
            if not key:
                raise RunwayError("RUNWAY_API_KEY is missing")
            client = httpx.Client(base_url="https://api.dev.runwayml.com",
                headers={"Authorization": "Bearer " + key,
                         "X-Runway-Version": "2024-11-06"},
                timeout=120, follow_redirects=False)
        self.client = client

    def submit(self, *args, **kwargs):
        raise RunwayError("Use the approval-bound reference video dispatch guard")

    def _media(self, bound, mime):
        binding(self.root, bound)
        path = (self.root / bound["path"]).resolve()
        if not path.is_relative_to(self.root):
            raise RunwayError("Media must be inside project")
        raw = path.read_bytes()
        if mime == "image/png" and not raw.startswith(b"\x89PNG\r\n\x1a\n"):
            raise RunwayError("Keyframe must be PNG")
        if mime == "video/mp4" and raw[4:8] != b"ftyp":
            raise RunwayError("Source must be MP4")
        uri = "data:" + mime + ";base64," + base64.b64encode(raw).decode()
        if len(uri) > 5_242_880:
            raise RunwayError("Inline media exceeds documented API limit")
        return path, uri

    def edit(self, plan):
        if plan.get("model") != "aleph2" or plan.get("provider") != "runway_api":
            raise RunwayError("Only the qualified Aleph2 API route is supported")
        name = plan["id"]
        if not re.fullmatch(r"[a-z][a-z0-9-]{0,50}", name):
            raise RunwayError("Invalid work item name")
        prompt = plan["prompt"]
        if not isinstance(prompt, str) or not 1 <= len(prompt.encode("utf-16-le")) // 2 <= 1000:
            raise RunwayError("Edit prompt must fit 1000 UTF16 units")
        source, video_uri = self._media(plan["video"], "video/mp4")
        _, image_uri = self._media(plan["keyframe"], "image/png")
        if not all(x in plan["inputs"] for x in [plan["video"], plan["keyframe"]]):
            raise RunwayError("Media must be in approval-bound inputs")
        meta = json.loads(subprocess.check_output(["ffprobe", "-v", "error",
            "-show_entries", "stream=codec_type,r_frame_rate,width,height:format=duration",
            "-of", "json", str(source)], stderr=subprocess.DEVNULL))
        duration = float(meta["format"]["duration"])
        streams = meta["streams"]
        video = [x for x in streams if x["codec_type"] == "video"]
        if len(video) != 1 or any(x["codec_type"] != "video" for x in streams):
            raise RunwayError("Exactly one silent video stream required")
        n, d = map(int, video[0]["r_frame_rate"].split("/"))
        if not 2 <= duration <= 4.01 or n / d > 30 or max(video[0]["width"], video[0]["height"]) > 1920:
            raise RunwayError("Source exceeds this trial's 2-4 second SDR envelope")
        # Conservative rounding to whole credits; never use this as actual billing.
        estimate = math.ceil(duration * 28 - 1e-4)
        if estimate > plan["max_request_usd"] * 100 + 1e-6:
            raise RunwayError("Reservation does not cover documented price")
        at = plan.get("keyframe_at", 0)
        if type(at) not in (int, float) or not math.isfinite(at) or not 0 <= at <= 1:
            raise RunwayError("Invalid keyframe position")
        path = self.output / f"{name}-1.json"
        try:
            fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
        except FileExistsError:
            raise RunwayError("Already claimed: poll/reconcile, never redispatch") from None
        with os.fdopen(fd, "w") as f:
            f.write('{"status":"CLAIMED"}\n'); f.flush(); os.fsync(f.fileno())
        record = dict(name=name, model="aleph2", status="DISPATCH_UNCERTAIN",
            plan_digest=pk.digest(plan), submitted_utc=utc_now(), duration=duration,
            prompt=prompt, inputs=plan["inputs"], keyframe_at=at,
            estimated_credits=estimate, actual_cost_usd=None)
        save_json(path, record)
        data = self._request("POST", "/v1/video_to_video", dict(model="aleph2",
            videoUri=video_uri, promptText=prompt,
            keyframes=[dict(uri=image_uri, at=at)]))
        try:
            task_id = str(uuid.UUID(data["id"]))
        except (KeyError, ValueError, TypeError):
            raise RunwayError("Missing task ID: charge unknown, do not resubmit") from None
        record.update(task_id=task_id, status="PENDING")
        if isinstance(data.get("estimatedCost"), dict):
            # Private provider estimate, never misrepresented as settled charges.
            record["provider_estimated_cost"] = data["estimatedCost"]
        save_json(path, record)
        return dict(id=task_id, status="PENDING", cost_usd=None,
                    estimated_credits=estimate)


class RunwayImageTrialProvider(RunwayEditProvider):
    """Director450's four-second image-led route, on the same campaign ledger.

    The host guard reserves first. Two initial attempts plus Director453's one
    approval-bound extension share the original campaign and unknown charges.
    """

    def generate(self, plan):
        name = plan.get("id")
        if (name not in {"image-one", "image-two", "image-three"}
                or plan.get("provider") != "runway_api"
                or plan.get("model") != "gen4.5"
                or plan.get("duration") != 4
                or "video" in plan or "keyframes" in plan):
            raise RunwayError("Only approved four-second image-led work items supported")
        prompt = plan.get("prompt")
        if not isinstance(prompt, str) or not 1 <= len(prompt.encode("utf-16-le")) // 2 <= 1000:
            raise RunwayError("Motion prompt must fit 1000 UTF16 units")
        if plan.get("max_request_usd", 0) < .48:
            raise RunwayError("Reservation must cover48credits")
        if plan.get("image") not in plan["inputs"]:
            raise RunwayError("Image must be in approval-bound inputs")
        if name == "image-two":
            # Actual evidence-led correction, not an automatic retry.
            prior = self.output / "image-one-1.json"
            if not prior.exists() or json.loads(prior.read_text()).get("status") != "SUCCEEDED":
                raise RunwayError("First output must be retrieved/reviewed before correction")
            binding(self.root, plan["correction_of"])
            review = pk.read_json(self.root, plan["correction_of"]["path"])
            if review.get("status") != "REJECTED" or not review.get("findings"):
                raise RunwayError("Correction requires explicit failed-evidence review")
        if name == "image-three":
            ext_binding = plan.get("extension")
            if not isinstance(ext_binding, dict):
                raise RunwayError("Third image request needs an explicit single-call extension")
            binding(self.root, ext_binding)
            ext = pk.read_json(self.root, ext_binding["path"])
            binding(self.root, ext["source"])
            if (ext.get("decision") != "approve_one_calibrated_image_retry"
                    or ext.get("work_item") != name or ext.get("max_calls") != 1
                    or ext.get("max_request_usd") != .48
                    or plan.get("max_request_usd") != .48
                    or (self.root/ext["ledger_path"]).resolve() != self.output/"budget.jsonl"):
                raise RunwayError("Extension does not match this fixed campaign/request")
            binding(self.root, plan["correction_of"])
            review = pk.read_json(self.root, plan["correction_of"]["path"])
            if review.get("director_verdict") != "450VIDEO_REJECTED":
                raise RunwayError("Third request must retain actual Director rejection")
        _, uri = self._media(plan["image"], "image/png")
        if len(uri) > 2_500_000:
            # Gen4.5 documented2MB unencoded PNG envelope, unlike Aleph5MBURI.
            raw_size = len(base64.b64decode(uri.split(",", 1)[1]))
            if raw_size > 2_000_000:
                raise RunwayError("Gen4.5 input needs an admitted bounded delivery derivative")
        path = self.output / f"{name}-1.json"
        try:
            fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
        except FileExistsError:
            raise RunwayError("Already claimed: poll/reconcile, never redispatch") from None
        with os.fdopen(fd, "w") as f:
            f.write('{"status":"CLAIMED"}\n'); f.flush(); os.fsync(f.fileno())
        record = dict(name=name, model="gen4.5", status="DISPATCH_UNCERTAIN",
            plan_digest=pk.digest(plan), submitted_utc=utc_now(), duration=4,
            prompt=prompt, inputs=plan["inputs"], estimated_credits=48,
            actual_cost_usd=None, ratio="720:1280")
        save_json(path, record)
        data = self._request("POST", "/v1/image_to_video", dict(model="gen4.5",
            duration=4, ratio="720:1280", promptText=prompt, promptImage=uri))
        try:
            task_id = str(uuid.UUID(data["id"]))
        except (KeyError, ValueError, TypeError):
            raise RunwayError("Missing task ID: charge unknown, do not resubmit") from None
        record.update(task_id=task_id, status="PENDING")
        save_json(path, record)
        return dict(id=task_id, status="PENDING", cost_usd=None, estimated_credits=48)
