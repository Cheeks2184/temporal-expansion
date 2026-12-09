# Independent tensor arithmetic for the mixed polarization

GPT-6 Luna xhigh, baseline 3f360fc. The worker checked the extrinsic-curvature term in the flat-slice Gauss relation. The following numbers and procedure are from its returned report.

Form K=−1.7 I+ε P+η Q+εη c R, with P,Q,R unit projectors along k,l,k+l and c in {−2.5,0,3.25}. Apply trace removal to (tr K)K−K² and transverse trace removal at k+l. Use the direct four-corner mixed central difference at h=0.03 with unit amplitude on each incoming Hessian. For k=(1,0,0) the three l directions give:

    (2,0,0)     zero matrix
    (0,1,0)     [[.25,-.25,0],[-.25,.25,0],[0,0,-.5]]
    (1,1,0)     [[.05,-.1,0],[-.1,.2,0],[0,0,-.25]]

Maximum entry discrepancy from the angular tensor was 3.2e−13 over all c and directions. The check concerns the initial electric tensor with the convention of note 206. It does not integrate radiation or metric evolution.
