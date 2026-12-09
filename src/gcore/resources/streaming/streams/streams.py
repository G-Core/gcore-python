# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Iterable, Optional
from typing_extensions import Literal

import httpx

from .clips import (
    ClipsResource,
    AsyncClipsResource,
    ClipsResourceWithRawResponse,
    AsyncClipsResourceWithRawResponse,
    ClipsResourceWithStreamingResponse,
    AsyncClipsResourceWithStreamingResponse,
)
from .overlays import (
    OverlaysResource,
    AsyncOverlaysResource,
    OverlaysResourceWithRawResponse,
    AsyncOverlaysResourceWithRawResponse,
    OverlaysResourceWithStreamingResponse,
    AsyncOverlaysResourceWithStreamingResponse,
)
from ...._types import Body, Omit, Query, Headers, NoneType, NotGiven, omit, not_given
from ...._utils import path_template, maybe_transform, async_maybe_transform
from ...._compat import cached_property
from ...._resource import SyncAPIResource, AsyncAPIResource
from ...._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from ....pagination import SyncPageStreaming, AsyncPageStreaming
from ...._base_client import AsyncPaginator, make_request_options
from ....types.streaming import stream_list_params, stream_create_params, stream_update_params
from ....types.streaming.video import Video
from ....types.streaming.stream import Stream
from ....types.streaming.stream_start_recording_response import StreamStartRecordingResponse

__all__ = ["StreamsResource", "AsyncStreamsResource"]


class StreamsResource(SyncAPIResource):
    @cached_property
    def clips(self) -> ClipsResource:
        return ClipsResource(self._client)

    @cached_property
    def overlays(self) -> OverlaysResource:
        return OverlaysResource(self._client)

    @cached_property
    def with_raw_response(self) -> StreamsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/G-Core/gcore-python#accessing-raw-response-data-eg-headers
        """
        return StreamsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> StreamsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/G-Core/gcore-python#with_streaming_response
        """
        return StreamsResourceWithStreamingResponse(self)

    def create(
        self,
        *,
        name: str,
        active: bool | Omit = omit,
        auto_record: bool | Omit = omit,
        broadcast_ids: Iterable[int] | Omit = omit,
        cdn_id: int | Omit = omit,
        client_entity_data: str | Omit = omit,
        client_user_id: int | Omit = omit,
        dvr_duration: int | Omit = omit,
        dvr_enabled: bool | Omit = omit,
        hls_mpegts_cc_tag: bool | Omit = omit,
        hls_mpegts_endlist_tag: bool | Omit = omit,
        html_overlay: bool | Omit = omit,
        projection: Literal["regular", "vr360", "vr180", "vr360tb"] | Omit = omit,
        pull: bool | Omit = omit,
        quality_set_id: int | Omit = omit,
        record_type: Literal["origin", "transcoded"] | Omit = omit,
        srt_passphrase: Optional[str] | Omit = omit,
        uri: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Stream:
        """
        Use this method to create a new live stream entity for broadcasting.

        The input in API may contain streams of different formats, including the most
        common ones RTMP, RTMPS, SRT, HLS. Note that multicast MPEG-TS over UDP and
        others are supported too, ask the Support Team please.

        For ingestion, you can use both PUSH and PULL methods.

        Also you can use the main and backup servers, which are geographically located
        in different locations. By default, any free ingest points in the world are
        used. Settings have been applied that deliver low-latency streams in the optimal
        way. If for some reason you need to set a fixed ingest point, or if you need to
        set the main and backup ingest points in the same region (for example, do not
        send streams outside the EU or US), then contact our Support Team.

        The output is HLS and MPEG-DASH with ABR. We transcode video for you by our
        cloud-based infrastructure. Default ABR ladder is up to 1080p Full HD. Premium
        encoding ABR ladder supports all qualities up to 8K HDR 60fps.

        All streams are Low Latency enabled. We support a delay of ±5 seconds for video
        streams by utilizing Common Media Application Format (CMAF) technology. So you
        obtain latency from the traditional ~30 seconds to ±5 seconds only by default.
        If you need legacy non-low-latency HLS, then look at HLS MPEG-TS delivery below.

        **Limit of live streams:** the limit of simultaneous live streams is not checked
        when you create or change a stream (including `active`), so these methods never
        return a limit error. This is the same for PUSH and PULL streams and for all
        protocols. A stream takes a slot only while it is live, so the limit is applied
        later, when the video actually starts. A PUSH stream is rejected or dropped,
        depending on the protocol (see the rejection reasons of `push_url_whip`). A PULL
        stream is started asynchronously, long after the API call and without any link
        to the state of the origin server, so the API has no error to return for it. If
        there is no free slot, the pull is not started. The stream stays `active: true`
        with `live: false` and starts automatically when another live stream stops and a
        slot is free. Use the `live` field of the stream to see its real state.

        You have access to additional functions such as:

        - DVR
        - Recording
        - Live clipping
        - Restreaming
        - (soon) AI Automatic Speech Recognition for subtitles/captions generating

        For more information see specific API methods, and the Knowledge Base.

        ![HTML Overlays](https://demo-files.gvideo.io/apidocs/low-latency-football.gif)

        Args:
          name: Stream name.

              Often used as a human-readable name for the stream, but can contain any text you
              wish. The values are not unique and may be repeated.

              Examples:

              - Conference in July
              - Stream #10003
              - Open-Air Camera #31 Backstage
              - 480fd499-2de2-4988-bc1a-a4eebe9818ee

          active: Stream switch between on and off. This is not an indicator of the status "stream
              is receiving and it is LIVE", but rather an on/off switch.

              When stream is switched off, there is no way to process it: PULL is deactivated
              and PUSH will return an error.

              - true – stream can be processed
              - false – stream is off, and cannot be processed

          auto_record: Enables automatic recording of the stream when it started. So you don't need to
              call recording manually.

              Result of recording is automatically added to video hosting. For details see the
              /streams/`start_recording` method and in knowledge base

              Values:

              - true – auto recording is enabled
              - false – auto recording is disabled

          broadcast_ids: IDs of broadcasts which will include this stream

          cdn_id: ID of custom CDN resource from which the content will be delivered (only if you
              know what you do)

          client_entity_data: Custom meta field designed to store your own extra information about a video
              entity: video source, video id, parameters, etc. We do not use this field in any
              way when processing the stream. You can store any data in any format (string,
              json, etc), saved as a text string. Example:
              `client_entity_data = '{ "seq_id": "1234567890", "name": "John Doe", "iat": 1516239022 }'`

          client_user_id: Custom meta field for storing the Identifier in your system. We do not use this
              field in any way when processing the stream. Example: `client_user_id = 1001`

          dvr_duration: DVR duration in seconds if DVR feature is enabled for the stream. So this is
              duration of how far the user can rewind the live stream.

              `dvr_duration` range is [30...14400].

              Maximum value is 4 hours = 14400 seconds. If you need more, ask the Support Team
              please.

          dvr_enabled:
              Enables DVR for the stream:

              - true – DVR is enabled
              - false – DVR is disabled

          hls_mpegts_cc_tag: Show closed captions (CEA-608) in the HLS MPEG-TS output.

              Values:

              - true – the HLS MPEG-TS master playlist (`master_mpegts.m3u8`) advertises the
                captions track
              - false – the playlist is unchanged

              **Input.** Your source must carry CEA-608 captions on channel CC1, embedded in
              the H.264 video (SEI user data), for both RTMP/RTMPS and SRT push. The platform
              does not create captions and cannot detect them in the source. If the stream has
              no captions, players will show a caption track with no text, so enable this only
              for sources with captions. Other caption channels (CC2–CC4) and CEA-708 services
              are not advertised.

              **Output.** HLS MPEG-TS only, in the `hls_mpegts_url` master playlist. DASH and
              HLS CMAF outputs are not changed. The master playlist gets one captions entry,
              and every video variant is linked to it:

              ```text
              #EXT-X-MEDIA:TYPE=CLOSED-CAPTIONS,GROUP-ID="cc",NAME="CC1",LANGUAGE="en",INSTREAM-ID="CC1",AUTOSELECT=YES
              #EXT-X-STREAM-INF:BANDWIDTH=985600,RESOLUTION=688x468,CODECS="avc1.64001e,mp4a.40.2",CLOSED-CAPTIONS="cc"
              ```

              The track name `CC1` and language `en` are fixed and cannot be changed.

              **How to turn on and check:**

              1. Set `hls_mpegts_cc_tag` to `true` when creating the stream, or update an
                 existing stream.
              2. Start (or restart) the push. The setting is applied when the stream starts,
                 so a stream that is already live will not change until you restart it.
              3. Open the `hls_mpegts_url` in a player with closed captions support, for
                 example Safari, or the hls.js demo player. Choose the "CC1" track in the
                 captions menu.

              **FFmpeg example.** Pass the captions through when you re-encode the video.
              Option `-a53cc 1` keeps CEA-608 data in the H.264 stream:

              ```text
              ffmpeg -re -i input_with_captions.ts -c:v libx264 -pix_fmt yuv420p -profile:v main -g 60 -a53cc 1 -c:a aac -b:a 128k -f flv "rtmp://<push_url>"
              ```

              You can check that your file or stream has captions with
              `ccextractor input_with_captions.ts`.

          hls_mpegts_endlist_tag: Add `#EXT-X-ENDLIST` tag within .m3u8 playlist after the last segment of a live
              stream when broadcast is ended.

          html_overlay: Switch on mode to insert and display real-time HTML overlay widgets on top of
              live streams

          projection: Visualization mode for 360° streams, how the stream is rendered in our web
              player ONLY. If you would like to show video 360° in an external video player,
              then use parameters of that video player.

              Modes:

              - regular – regular “flat” stream
              - vr360 – display stream in 360° mode
              - vr180 – display stream in 180° mode
              - vr360tb – display stream in 3D 360° mode Top-Bottom

          pull: Indicates if stream is pulled from external server or not. Has two possible
              values:

              - true – stream is received by PULL method. Use this when need to get stream
                from external server.
              - false – stream is received by PUSH method. Use this when need to send stream
                from end-device to our Streaming Platform, i.e. from your encoder, mobile app
                or OBS Studio.

          quality_set_id: Custom quality set ID for transcoding, if transcoding is required according to
              your conditions. Look at GET /`quality_sets` method

          record_type: Method of recording a stream. Specifies the source from which the stream will be
              recorded: original or transcoded.

              Types:

              - "origin" – To record RTMP/SRT/etc original clean media source.
              - "transcoded" – To record the output transcoded version of the stream,
                including overlays, texts, logos, etc. additional media layers.

          srt_passphrase: Passphrase for encrypted SRT PUSH ingest.

              If set, the sender must use the same passphrase when pushing to primary
              `push_url_srt` or backup `backup_push_url_srt` ingest points.

              The passphrase must be 10–80 characters long and may contain only printable
              ASCII characters: English letters, digits, and punctuation. Whitespace and
              non-ASCII characters are not allowed.

              To clear the passphrase, update the stream with `"srt_passphrase": null`.

          uri: When using PULL method, this is the URL to pull a stream from.

              You can specify multiple addresses separated by a space (" "), so you can
              organize a backup plan. In this case, the specified addresses will be selected
              one by one using round robin scheduling. If the first address does not respond,
              then the next one in the list will be automatically requested, returning to the
              first and so on in a circle. Also, if the successfully working stream stops
              sending data, then the next one will be selected according to the same scheme.

              After 2 hours of inactivity of your original stream, the system stops PULL
              requests and the stream is deactivated (the "active" field switches to "false").

              Please, note that this field is for PULL only, so is not suitable for PUSH. Look
              at fields "push_url" and "push_url_srt" from GET method.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._post(
            "/streaming/streams",
            body=maybe_transform(
                {
                    "name": name,
                    "active": active,
                    "auto_record": auto_record,
                    "broadcast_ids": broadcast_ids,
                    "cdn_id": cdn_id,
                    "client_entity_data": client_entity_data,
                    "client_user_id": client_user_id,
                    "dvr_duration": dvr_duration,
                    "dvr_enabled": dvr_enabled,
                    "hls_mpegts_cc_tag": hls_mpegts_cc_tag,
                    "hls_mpegts_endlist_tag": hls_mpegts_endlist_tag,
                    "html_overlay": html_overlay,
                    "projection": projection,
                    "pull": pull,
                    "quality_set_id": quality_set_id,
                    "record_type": record_type,
                    "srt_passphrase": srt_passphrase,
                    "uri": uri,
                },
                stream_create_params.StreamCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=Stream,
        )

    def update(
        self,
        stream_id: int,
        *,
        stream: stream_update_params.Stream | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Stream:
        """
        Updates stream settings.

        The limit of live streams is not checked here, even when you change `active`. It
        is applied when the video starts, see the description of "Create live stream".

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._patch(
            path_template("/streaming/streams/{stream_id}", stream_id=stream_id),
            body=maybe_transform({"stream": stream}, stream_update_params.StreamUpdateParams),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=Stream,
        )

    def list(
        self,
        *,
        page: int | Omit = omit,
        with_broadcasts: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SyncPageStreaming[Stream]:
        """Returns a list of streams

        Args:
          page: Query parameter.

        Use it to list the paginated content

          with_broadcasts: Query parameter. Set to 1 to get details of the broadcasts associated with the
              stream

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get_api_list(
            "/streaming/streams",
            page=SyncPageStreaming[Stream],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "page": page,
                        "with_broadcasts": with_broadcasts,
                    },
                    stream_list_params.StreamListParams,
                ),
            ),
            model=Stream,
        )

    def delete(
        self,
        stream_id: int,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """
        Delete a live stream.

        After deleting the live stream, all associated data is deleted: settings, PUSH
        and PULL links, video playback links, etc.

        Live stream information is deleted permanently and irreversibly. Therefore, it
        is impossible to restore data and files after this.

        But if the live had recordings, they continue to remain independent Video
        entities. The "stream_id" parameter will simply point to a stream that no longer
        exists.

        Perhaps, instead of deleting, you may use the stream deactivation:

        ```
        PATCH / videos / {stream_id}
        {"active": false}
        ```

        For details, see the Product Documentation.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return self._delete(
            path_template("/streaming/streams/{stream_id}", stream_id=stream_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NoneType,
        )

    def clear_dvr(
        self,
        stream_id: int,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """
        Clear live stream DVR

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return self._put(
            path_template("/streaming/streams/{stream_id}/dvr_cleanup", stream_id=stream_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NoneType,
        )

    def get(
        self,
        stream_id: int,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Stream:
        """
        Returns the complete details of a specific live stream, including its current
        state, configuration, and URLs for ingestion and playback.

        Current State You can determine the real-time status of your broadcast using
        these fields:

        - `active`: Whether the stream is enabled in your account.
        - `live`: `true` if the primary ingest point is receiving a signal.
        - Backup fields like `backup_live` show if the redundant ingest is active.
        - `active_ingest_region_primary` and `active_ingest_region_backup`: actual
          ingest regions currently receiving the primary and backup streams. These
          values are `null` when the corresponding ingest is not active.

        Ingestion URLs The response includes URLs for various ingestion protocols to
        start your broadcast:

        - **RTMP/RTMPS**: `push_url` and `backup_push_url`.
        - **SRT**: `push_url_srt` and `backup_push_url_srt`.
        - **WebRTC (WHIP)**: `push_url_whip`.

        Playback URLs & Low Latency The platform provides several Adaptive Bitrate (ABR)
        playback options. Modern delivery utilizes Common Media Application Format
        (CMAF) to achieve Low Latency (±5 seconds):

        - **LL-HLS (HLS CMAF)**: `hls_cmaf_url`. Recommended for most modern players to
          get aka Low Latency (LL-HLS).
        - **LL-DASH (MPEG-DASH CMAF)**: `dash_url`. Optimized for web and Android to get
          aka Low Latency (LL-DASH).
        - **Legacy HLS (MPEG-TS)**: `hls_mpegts_url`.

        **Choosing the right link:** Low Latency technology (CMAF) provides the best
        low-latency experience but requires a stable internet connection. Use the
        **MPEG-TS** URL for outdated legacy devices or in cases where the viewer's
        internet connection is unstable and they see buffering, as this format is more
        resilient.

        ![Live Preview](https://demo-files.gvideo.io/apidocs/demo-live.gif)

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get(
            path_template("/streaming/streams/{stream_id}", stream_id=stream_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=Stream,
        )

    def start_recording(
        self,
        stream_id: int,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> StreamStartRecordingResponse:
        """
        Start recording a stream.

        Stream will be recorded and automatically saved in our video hosting as a
        separate video VOD:

        - ID of the stream from which the recording was organized is added to
          "stream_id" field. You can find the video by that value later.
        - Title of the video is based on pattern "Stream Record: {`stream_title`},
          {`recording_end_time_utc`}".
        - Recording start time is stored in "recording_started_at" field.
        - You can record the original stream or the transcoded one. Only the transcoded
          version will contain overlays. Set the appropriate recording method when
          creating the stream or before calling this recording method. Details in the
          "record_type" parameter of the stream.
        - If you have access to the premium feature of saving the original stream (so
          not just transcoded renditions), then the link to the original file will be in
          the "origin_url" field. The original file is stored for up to 7 days and is
          then deleted automatically. By default, custom retention for original recorded
          files is not available. For enterprise customers, this retention policy can be
          adjusted individually upon request. Look at the description of the field how
          to use it.

        Stream must be live for the recording to start, please check fields "live"
        and/or "backup_live". After the recording starts, field "recording" will switch
        to "true", and the recording duration in seconds will appear in the
        "recording_duration" field.

        Please, keep in mind that recording doesn't start instantly, it takes ±3-7
        seconds to initialize the process after executing this method.

        Stream recording stops when:

        - Explicit execution of the method /`stop_recording`. In this case, the file
          will be completely saved and closed. When you execute the stream recording
          method again, the recording will be made to a new video file.
        - When sending the stream stops on the client side, or stops accidentally. In
          this case, recording process is waiting for 10 seconds to resume recording:

        - If the stream resumes within that period, recording will continue to the same
          file.
        - After that period, the file will be completely saved and closed.
        - If the stream suddenly resumes after this period, the recording will go to a
          new file, because old file is closed already. Please, also note that if you
          have long broadcasts, the recording will be cut into 4-hour videos. This value
          is fixed, but can be changed upon request to the Support Team.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._put(
            path_template("/streaming/streams/{stream_id}/start_recording", stream_id=stream_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=StreamStartRecordingResponse,
        )

    def stop_recording(
        self,
        stream_id: int,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Video:
        """
        Stop recording a stream.

        Stream must be in "recording: true" state for recording to be stopped.

        If there was a recording, the created video entity will be returned. Otherwise
        the response will be empty. Please see conditions and restrictions for recording
        a stream in the description of method /`start_recording`.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._put(
            path_template("/streaming/streams/{stream_id}/stop_recording", stream_id=stream_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=Video,
        )


class AsyncStreamsResource(AsyncAPIResource):
    @cached_property
    def clips(self) -> AsyncClipsResource:
        return AsyncClipsResource(self._client)

    @cached_property
    def overlays(self) -> AsyncOverlaysResource:
        return AsyncOverlaysResource(self._client)

    @cached_property
    def with_raw_response(self) -> AsyncStreamsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/G-Core/gcore-python#accessing-raw-response-data-eg-headers
        """
        return AsyncStreamsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncStreamsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/G-Core/gcore-python#with_streaming_response
        """
        return AsyncStreamsResourceWithStreamingResponse(self)

    async def create(
        self,
        *,
        name: str,
        active: bool | Omit = omit,
        auto_record: bool | Omit = omit,
        broadcast_ids: Iterable[int] | Omit = omit,
        cdn_id: int | Omit = omit,
        client_entity_data: str | Omit = omit,
        client_user_id: int | Omit = omit,
        dvr_duration: int | Omit = omit,
        dvr_enabled: bool | Omit = omit,
        hls_mpegts_cc_tag: bool | Omit = omit,
        hls_mpegts_endlist_tag: bool | Omit = omit,
        html_overlay: bool | Omit = omit,
        projection: Literal["regular", "vr360", "vr180", "vr360tb"] | Omit = omit,
        pull: bool | Omit = omit,
        quality_set_id: int | Omit = omit,
        record_type: Literal["origin", "transcoded"] | Omit = omit,
        srt_passphrase: Optional[str] | Omit = omit,
        uri: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Stream:
        """
        Use this method to create a new live stream entity for broadcasting.

        The input in API may contain streams of different formats, including the most
        common ones RTMP, RTMPS, SRT, HLS. Note that multicast MPEG-TS over UDP and
        others are supported too, ask the Support Team please.

        For ingestion, you can use both PUSH and PULL methods.

        Also you can use the main and backup servers, which are geographically located
        in different locations. By default, any free ingest points in the world are
        used. Settings have been applied that deliver low-latency streams in the optimal
        way. If for some reason you need to set a fixed ingest point, or if you need to
        set the main and backup ingest points in the same region (for example, do not
        send streams outside the EU or US), then contact our Support Team.

        The output is HLS and MPEG-DASH with ABR. We transcode video for you by our
        cloud-based infrastructure. Default ABR ladder is up to 1080p Full HD. Premium
        encoding ABR ladder supports all qualities up to 8K HDR 60fps.

        All streams are Low Latency enabled. We support a delay of ±5 seconds for video
        streams by utilizing Common Media Application Format (CMAF) technology. So you
        obtain latency from the traditional ~30 seconds to ±5 seconds only by default.
        If you need legacy non-low-latency HLS, then look at HLS MPEG-TS delivery below.

        **Limit of live streams:** the limit of simultaneous live streams is not checked
        when you create or change a stream (including `active`), so these methods never
        return a limit error. This is the same for PUSH and PULL streams and for all
        protocols. A stream takes a slot only while it is live, so the limit is applied
        later, when the video actually starts. A PUSH stream is rejected or dropped,
        depending on the protocol (see the rejection reasons of `push_url_whip`). A PULL
        stream is started asynchronously, long after the API call and without any link
        to the state of the origin server, so the API has no error to return for it. If
        there is no free slot, the pull is not started. The stream stays `active: true`
        with `live: false` and starts automatically when another live stream stops and a
        slot is free. Use the `live` field of the stream to see its real state.

        You have access to additional functions such as:

        - DVR
        - Recording
        - Live clipping
        - Restreaming
        - (soon) AI Automatic Speech Recognition for subtitles/captions generating

        For more information see specific API methods, and the Knowledge Base.

        ![HTML Overlays](https://demo-files.gvideo.io/apidocs/low-latency-football.gif)

        Args:
          name: Stream name.

              Often used as a human-readable name for the stream, but can contain any text you
              wish. The values are not unique and may be repeated.

              Examples:

              - Conference in July
              - Stream #10003
              - Open-Air Camera #31 Backstage
              - 480fd499-2de2-4988-bc1a-a4eebe9818ee

          active: Stream switch between on and off. This is not an indicator of the status "stream
              is receiving and it is LIVE", but rather an on/off switch.

              When stream is switched off, there is no way to process it: PULL is deactivated
              and PUSH will return an error.

              - true – stream can be processed
              - false – stream is off, and cannot be processed

          auto_record: Enables automatic recording of the stream when it started. So you don't need to
              call recording manually.

              Result of recording is automatically added to video hosting. For details see the
              /streams/`start_recording` method and in knowledge base

              Values:

              - true – auto recording is enabled
              - false – auto recording is disabled

          broadcast_ids: IDs of broadcasts which will include this stream

          cdn_id: ID of custom CDN resource from which the content will be delivered (only if you
              know what you do)

          client_entity_data: Custom meta field designed to store your own extra information about a video
              entity: video source, video id, parameters, etc. We do not use this field in any
              way when processing the stream. You can store any data in any format (string,
              json, etc), saved as a text string. Example:
              `client_entity_data = '{ "seq_id": "1234567890", "name": "John Doe", "iat": 1516239022 }'`

          client_user_id: Custom meta field for storing the Identifier in your system. We do not use this
              field in any way when processing the stream. Example: `client_user_id = 1001`

          dvr_duration: DVR duration in seconds if DVR feature is enabled for the stream. So this is
              duration of how far the user can rewind the live stream.

              `dvr_duration` range is [30...14400].

              Maximum value is 4 hours = 14400 seconds. If you need more, ask the Support Team
              please.

          dvr_enabled:
              Enables DVR for the stream:

              - true – DVR is enabled
              - false – DVR is disabled

          hls_mpegts_cc_tag: Show closed captions (CEA-608) in the HLS MPEG-TS output.

              Values:

              - true – the HLS MPEG-TS master playlist (`master_mpegts.m3u8`) advertises the
                captions track
              - false – the playlist is unchanged

              **Input.** Your source must carry CEA-608 captions on channel CC1, embedded in
              the H.264 video (SEI user data), for both RTMP/RTMPS and SRT push. The platform
              does not create captions and cannot detect them in the source. If the stream has
              no captions, players will show a caption track with no text, so enable this only
              for sources with captions. Other caption channels (CC2–CC4) and CEA-708 services
              are not advertised.

              **Output.** HLS MPEG-TS only, in the `hls_mpegts_url` master playlist. DASH and
              HLS CMAF outputs are not changed. The master playlist gets one captions entry,
              and every video variant is linked to it:

              ```text
              #EXT-X-MEDIA:TYPE=CLOSED-CAPTIONS,GROUP-ID="cc",NAME="CC1",LANGUAGE="en",INSTREAM-ID="CC1",AUTOSELECT=YES
              #EXT-X-STREAM-INF:BANDWIDTH=985600,RESOLUTION=688x468,CODECS="avc1.64001e,mp4a.40.2",CLOSED-CAPTIONS="cc"
              ```

              The track name `CC1` and language `en` are fixed and cannot be changed.

              **How to turn on and check:**

              1. Set `hls_mpegts_cc_tag` to `true` when creating the stream, or update an
                 existing stream.
              2. Start (or restart) the push. The setting is applied when the stream starts,
                 so a stream that is already live will not change until you restart it.
              3. Open the `hls_mpegts_url` in a player with closed captions support, for
                 example Safari, or the hls.js demo player. Choose the "CC1" track in the
                 captions menu.

              **FFmpeg example.** Pass the captions through when you re-encode the video.
              Option `-a53cc 1` keeps CEA-608 data in the H.264 stream:

              ```text
              ffmpeg -re -i input_with_captions.ts -c:v libx264 -pix_fmt yuv420p -profile:v main -g 60 -a53cc 1 -c:a aac -b:a 128k -f flv "rtmp://<push_url>"
              ```

              You can check that your file or stream has captions with
              `ccextractor input_with_captions.ts`.

          hls_mpegts_endlist_tag: Add `#EXT-X-ENDLIST` tag within .m3u8 playlist after the last segment of a live
              stream when broadcast is ended.

          html_overlay: Switch on mode to insert and display real-time HTML overlay widgets on top of
              live streams

          projection: Visualization mode for 360° streams, how the stream is rendered in our web
              player ONLY. If you would like to show video 360° in an external video player,
              then use parameters of that video player.

              Modes:

              - regular – regular “flat” stream
              - vr360 – display stream in 360° mode
              - vr180 – display stream in 180° mode
              - vr360tb – display stream in 3D 360° mode Top-Bottom

          pull: Indicates if stream is pulled from external server or not. Has two possible
              values:

              - true – stream is received by PULL method. Use this when need to get stream
                from external server.
              - false – stream is received by PUSH method. Use this when need to send stream
                from end-device to our Streaming Platform, i.e. from your encoder, mobile app
                or OBS Studio.

          quality_set_id: Custom quality set ID for transcoding, if transcoding is required according to
              your conditions. Look at GET /`quality_sets` method

          record_type: Method of recording a stream. Specifies the source from which the stream will be
              recorded: original or transcoded.

              Types:

              - "origin" – To record RTMP/SRT/etc original clean media source.
              - "transcoded" – To record the output transcoded version of the stream,
                including overlays, texts, logos, etc. additional media layers.

          srt_passphrase: Passphrase for encrypted SRT PUSH ingest.

              If set, the sender must use the same passphrase when pushing to primary
              `push_url_srt` or backup `backup_push_url_srt` ingest points.

              The passphrase must be 10–80 characters long and may contain only printable
              ASCII characters: English letters, digits, and punctuation. Whitespace and
              non-ASCII characters are not allowed.

              To clear the passphrase, update the stream with `"srt_passphrase": null`.

          uri: When using PULL method, this is the URL to pull a stream from.

              You can specify multiple addresses separated by a space (" "), so you can
              organize a backup plan. In this case, the specified addresses will be selected
              one by one using round robin scheduling. If the first address does not respond,
              then the next one in the list will be automatically requested, returning to the
              first and so on in a circle. Also, if the successfully working stream stops
              sending data, then the next one will be selected according to the same scheme.

              After 2 hours of inactivity of your original stream, the system stops PULL
              requests and the stream is deactivated (the "active" field switches to "false").

              Please, note that this field is for PULL only, so is not suitable for PUSH. Look
              at fields "push_url" and "push_url_srt" from GET method.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._post(
            "/streaming/streams",
            body=await async_maybe_transform(
                {
                    "name": name,
                    "active": active,
                    "auto_record": auto_record,
                    "broadcast_ids": broadcast_ids,
                    "cdn_id": cdn_id,
                    "client_entity_data": client_entity_data,
                    "client_user_id": client_user_id,
                    "dvr_duration": dvr_duration,
                    "dvr_enabled": dvr_enabled,
                    "hls_mpegts_cc_tag": hls_mpegts_cc_tag,
                    "hls_mpegts_endlist_tag": hls_mpegts_endlist_tag,
                    "html_overlay": html_overlay,
                    "projection": projection,
                    "pull": pull,
                    "quality_set_id": quality_set_id,
                    "record_type": record_type,
                    "srt_passphrase": srt_passphrase,
                    "uri": uri,
                },
                stream_create_params.StreamCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=Stream,
        )

    async def update(
        self,
        stream_id: int,
        *,
        stream: stream_update_params.Stream | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Stream:
        """
        Updates stream settings.

        The limit of live streams is not checked here, even when you change `active`. It
        is applied when the video starts, see the description of "Create live stream".

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._patch(
            path_template("/streaming/streams/{stream_id}", stream_id=stream_id),
            body=await async_maybe_transform({"stream": stream}, stream_update_params.StreamUpdateParams),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=Stream,
        )

    def list(
        self,
        *,
        page: int | Omit = omit,
        with_broadcasts: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncPaginator[Stream, AsyncPageStreaming[Stream]]:
        """Returns a list of streams

        Args:
          page: Query parameter.

        Use it to list the paginated content

          with_broadcasts: Query parameter. Set to 1 to get details of the broadcasts associated with the
              stream

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get_api_list(
            "/streaming/streams",
            page=AsyncPageStreaming[Stream],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "page": page,
                        "with_broadcasts": with_broadcasts,
                    },
                    stream_list_params.StreamListParams,
                ),
            ),
            model=Stream,
        )

    async def delete(
        self,
        stream_id: int,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """
        Delete a live stream.

        After deleting the live stream, all associated data is deleted: settings, PUSH
        and PULL links, video playback links, etc.

        Live stream information is deleted permanently and irreversibly. Therefore, it
        is impossible to restore data and files after this.

        But if the live had recordings, they continue to remain independent Video
        entities. The "stream_id" parameter will simply point to a stream that no longer
        exists.

        Perhaps, instead of deleting, you may use the stream deactivation:

        ```
        PATCH / videos / {stream_id}
        {"active": false}
        ```

        For details, see the Product Documentation.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return await self._delete(
            path_template("/streaming/streams/{stream_id}", stream_id=stream_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NoneType,
        )

    async def clear_dvr(
        self,
        stream_id: int,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """
        Clear live stream DVR

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return await self._put(
            path_template("/streaming/streams/{stream_id}/dvr_cleanup", stream_id=stream_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NoneType,
        )

    async def get(
        self,
        stream_id: int,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Stream:
        """
        Returns the complete details of a specific live stream, including its current
        state, configuration, and URLs for ingestion and playback.

        Current State You can determine the real-time status of your broadcast using
        these fields:

        - `active`: Whether the stream is enabled in your account.
        - `live`: `true` if the primary ingest point is receiving a signal.
        - Backup fields like `backup_live` show if the redundant ingest is active.
        - `active_ingest_region_primary` and `active_ingest_region_backup`: actual
          ingest regions currently receiving the primary and backup streams. These
          values are `null` when the corresponding ingest is not active.

        Ingestion URLs The response includes URLs for various ingestion protocols to
        start your broadcast:

        - **RTMP/RTMPS**: `push_url` and `backup_push_url`.
        - **SRT**: `push_url_srt` and `backup_push_url_srt`.
        - **WebRTC (WHIP)**: `push_url_whip`.

        Playback URLs & Low Latency The platform provides several Adaptive Bitrate (ABR)
        playback options. Modern delivery utilizes Common Media Application Format
        (CMAF) to achieve Low Latency (±5 seconds):

        - **LL-HLS (HLS CMAF)**: `hls_cmaf_url`. Recommended for most modern players to
          get aka Low Latency (LL-HLS).
        - **LL-DASH (MPEG-DASH CMAF)**: `dash_url`. Optimized for web and Android to get
          aka Low Latency (LL-DASH).
        - **Legacy HLS (MPEG-TS)**: `hls_mpegts_url`.

        **Choosing the right link:** Low Latency technology (CMAF) provides the best
        low-latency experience but requires a stable internet connection. Use the
        **MPEG-TS** URL for outdated legacy devices or in cases where the viewer's
        internet connection is unstable and they see buffering, as this format is more
        resilient.

        ![Live Preview](https://demo-files.gvideo.io/apidocs/demo-live.gif)

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._get(
            path_template("/streaming/streams/{stream_id}", stream_id=stream_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=Stream,
        )

    async def start_recording(
        self,
        stream_id: int,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> StreamStartRecordingResponse:
        """
        Start recording a stream.

        Stream will be recorded and automatically saved in our video hosting as a
        separate video VOD:

        - ID of the stream from which the recording was organized is added to
          "stream_id" field. You can find the video by that value later.
        - Title of the video is based on pattern "Stream Record: {`stream_title`},
          {`recording_end_time_utc`}".
        - Recording start time is stored in "recording_started_at" field.
        - You can record the original stream or the transcoded one. Only the transcoded
          version will contain overlays. Set the appropriate recording method when
          creating the stream or before calling this recording method. Details in the
          "record_type" parameter of the stream.
        - If you have access to the premium feature of saving the original stream (so
          not just transcoded renditions), then the link to the original file will be in
          the "origin_url" field. The original file is stored for up to 7 days and is
          then deleted automatically. By default, custom retention for original recorded
          files is not available. For enterprise customers, this retention policy can be
          adjusted individually upon request. Look at the description of the field how
          to use it.

        Stream must be live for the recording to start, please check fields "live"
        and/or "backup_live". After the recording starts, field "recording" will switch
        to "true", and the recording duration in seconds will appear in the
        "recording_duration" field.

        Please, keep in mind that recording doesn't start instantly, it takes ±3-7
        seconds to initialize the process after executing this method.

        Stream recording stops when:

        - Explicit execution of the method /`stop_recording`. In this case, the file
          will be completely saved and closed. When you execute the stream recording
          method again, the recording will be made to a new video file.
        - When sending the stream stops on the client side, or stops accidentally. In
          this case, recording process is waiting for 10 seconds to resume recording:

        - If the stream resumes within that period, recording will continue to the same
          file.
        - After that period, the file will be completely saved and closed.
        - If the stream suddenly resumes after this period, the recording will go to a
          new file, because old file is closed already. Please, also note that if you
          have long broadcasts, the recording will be cut into 4-hour videos. This value
          is fixed, but can be changed upon request to the Support Team.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._put(
            path_template("/streaming/streams/{stream_id}/start_recording", stream_id=stream_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=StreamStartRecordingResponse,
        )

    async def stop_recording(
        self,
        stream_id: int,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Video:
        """
        Stop recording a stream.

        Stream must be in "recording: true" state for recording to be stopped.

        If there was a recording, the created video entity will be returned. Otherwise
        the response will be empty. Please see conditions and restrictions for recording
        a stream in the description of method /`start_recording`.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._put(
            path_template("/streaming/streams/{stream_id}/stop_recording", stream_id=stream_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=Video,
        )


class StreamsResourceWithRawResponse:
    def __init__(self, streams: StreamsResource) -> None:
        self._streams = streams

        self.create = to_raw_response_wrapper(
            streams.create,
        )
        self.update = to_raw_response_wrapper(
            streams.update,
        )
        self.list = to_raw_response_wrapper(
            streams.list,
        )
        self.delete = to_raw_response_wrapper(
            streams.delete,
        )
        self.clear_dvr = to_raw_response_wrapper(
            streams.clear_dvr,
        )
        self.get = to_raw_response_wrapper(
            streams.get,
        )
        self.start_recording = to_raw_response_wrapper(
            streams.start_recording,
        )
        self.stop_recording = to_raw_response_wrapper(
            streams.stop_recording,
        )

    @cached_property
    def clips(self) -> ClipsResourceWithRawResponse:
        return ClipsResourceWithRawResponse(self._streams.clips)

    @cached_property
    def overlays(self) -> OverlaysResourceWithRawResponse:
        return OverlaysResourceWithRawResponse(self._streams.overlays)


class AsyncStreamsResourceWithRawResponse:
    def __init__(self, streams: AsyncStreamsResource) -> None:
        self._streams = streams

        self.create = async_to_raw_response_wrapper(
            streams.create,
        )
        self.update = async_to_raw_response_wrapper(
            streams.update,
        )
        self.list = async_to_raw_response_wrapper(
            streams.list,
        )
        self.delete = async_to_raw_response_wrapper(
            streams.delete,
        )
        self.clear_dvr = async_to_raw_response_wrapper(
            streams.clear_dvr,
        )
        self.get = async_to_raw_response_wrapper(
            streams.get,
        )
        self.start_recording = async_to_raw_response_wrapper(
            streams.start_recording,
        )
        self.stop_recording = async_to_raw_response_wrapper(
            streams.stop_recording,
        )

    @cached_property
    def clips(self) -> AsyncClipsResourceWithRawResponse:
        return AsyncClipsResourceWithRawResponse(self._streams.clips)

    @cached_property
    def overlays(self) -> AsyncOverlaysResourceWithRawResponse:
        return AsyncOverlaysResourceWithRawResponse(self._streams.overlays)


class StreamsResourceWithStreamingResponse:
    def __init__(self, streams: StreamsResource) -> None:
        self._streams = streams

        self.create = to_streamed_response_wrapper(
            streams.create,
        )
        self.update = to_streamed_response_wrapper(
            streams.update,
        )
        self.list = to_streamed_response_wrapper(
            streams.list,
        )
        self.delete = to_streamed_response_wrapper(
            streams.delete,
        )
        self.clear_dvr = to_streamed_response_wrapper(
            streams.clear_dvr,
        )
        self.get = to_streamed_response_wrapper(
            streams.get,
        )
        self.start_recording = to_streamed_response_wrapper(
            streams.start_recording,
        )
        self.stop_recording = to_streamed_response_wrapper(
            streams.stop_recording,
        )

    @cached_property
    def clips(self) -> ClipsResourceWithStreamingResponse:
        return ClipsResourceWithStreamingResponse(self._streams.clips)

    @cached_property
    def overlays(self) -> OverlaysResourceWithStreamingResponse:
        return OverlaysResourceWithStreamingResponse(self._streams.overlays)


class AsyncStreamsResourceWithStreamingResponse:
    def __init__(self, streams: AsyncStreamsResource) -> None:
        self._streams = streams

        self.create = async_to_streamed_response_wrapper(
            streams.create,
        )
        self.update = async_to_streamed_response_wrapper(
            streams.update,
        )
        self.list = async_to_streamed_response_wrapper(
            streams.list,
        )
        self.delete = async_to_streamed_response_wrapper(
            streams.delete,
        )
        self.clear_dvr = async_to_streamed_response_wrapper(
            streams.clear_dvr,
        )
        self.get = async_to_streamed_response_wrapper(
            streams.get,
        )
        self.start_recording = async_to_streamed_response_wrapper(
            streams.start_recording,
        )
        self.stop_recording = async_to_streamed_response_wrapper(
            streams.stop_recording,
        )

    @cached_property
    def clips(self) -> AsyncClipsResourceWithStreamingResponse:
        return AsyncClipsResourceWithStreamingResponse(self._streams.clips)

    @cached_property
    def overlays(self) -> AsyncOverlaysResourceWithStreamingResponse:
        return AsyncOverlaysResourceWithStreamingResponse(self._streams.overlays)
